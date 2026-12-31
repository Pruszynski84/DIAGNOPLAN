import base64
import html
import importlib
import json
import re
import uuid
from datetime import date, datetime, time, timedelta
from pathlib import Path
import streamlit as st

from baza_badan import EXAMS
from baza_porownan import COMPARISON_CATEGORIES, RADIOLOGY_COMPARISONS
import baza_placowek as _placowki_mod
if not hasattr(_placowki_mod, "find_nearest_facilities_by_coords") or not hasattr(
    _placowki_mod, "find_nearest_facilities"
):
    _placowki_mod = importlib.reload(_placowki_mod)

from baza_placowek import FACILITIES, get_available_cities, search_facilities


def _fallback_find_nearest_facilities(city_query: str, exam_key: str | None = None, max_cities: int = 3) -> dict:
    return {"resolved_city": None, "nearest_primary": [], "nearest_other": []}


def _fallback_find_nearest_facilities_by_coords(
    lat: float,
    lon: float,
    exam_key: str | None = None,
    location_label: str = "",
    max_cities: int = 3,
) -> dict:
    return {"resolved_city": location_label or None, "nearest_primary": [], "nearest_other": [], "in_city": False}


find_nearest_facilities = getattr(_placowki_mod, "find_nearest_facilities", _fallback_find_nearest_facilities)
find_nearest_facilities_by_coords = getattr(
    _placowki_mod, "find_nearest_facilities_by_coords", _fallback_find_nearest_facilities_by_coords
)
from baza_wiedzy import COMMON_RADIOLOGY_GLOSSARY, INTERPRETATION_NOTICE, KNOWLEDGE_BASE
from ikony import get_exam_svg_data_uri, get_variant_svg_data_uri
import logika as _logika_mod
if not hasattr(_logika_mod, "analyze_exam_conflicts") or not hasattr(_logika_mod, "sort_exams_by_date"):
    _logika_mod = importlib.reload(_logika_mod)

from logika import (
    build_ics_calendar,
    days_until,
    get_daily_message,
    get_upcoming_exams,
    safe_ics_filename,
)


def _fallback_analyze_exam_conflicts(
    new_entry: dict,
    saved_exams: list[dict],
    exclude_id: str | None = None,
) -> dict:
    """Bezpieczny fallback, gdyby na serwerze był wgrany starszy plik logika.py."""
    return {
        "has_warnings": False,
        "has_high": False,
        "has_contrast_issue": False,
        "recommend_date_change": False,
        "same_day_count": 0,
        "day_summary": [],
        "warnings": [],
        "suggested_date": None,
        "suggested_time": None,
        "new_duration_label": "30 min",
    }


def _fallback_sort_exams_by_date(saved_exams: list[dict]) -> list[dict]:
    upcoming = [e for e in saved_exams if days_until(e["date"]) >= 0]
    past = [e for e in saved_exams if days_until(e["date"]) < 0]
    return sorted(upcoming, key=lambda x: (x["date"], x["time"])) + sorted(
        past, key=lambda x: (x["date"], x["time"]), reverse=True
    )


analyze_exam_conflicts = getattr(_logika_mod, "analyze_exam_conflicts", _fallback_analyze_exam_conflicts)
sort_exams_by_date = getattr(_logika_mod, "sort_exams_by_date", _fallback_sort_exams_by_date)

import pamiec_urzadzenia as _pamiec_mod
if not hasattr(_pamiec_mod, "request_device_location"):
    _pamiec_mod = importlib.reload(_pamiec_mod)

from pamiec_urzadzenia import (
    init_device_storage_state,
    mark_device_storage_dirty,
    sync_device_storage,
)


def _fallback_request_device_location() -> None:
    st.session_state.locate_status = "failed"


request_device_location = getattr(_pamiec_mod, "request_device_location", _fallback_request_device_location)
import style as _style_mod
from style import get_css

_APP_ICON_PATH = Path(__file__).resolve().parent / "app_icon.png"

st.set_page_config(
    page_title="DIAGNOPLAN",
    page_icon=str(_APP_ICON_PATH) if _APP_ICON_PATH.exists() else "🩺",
    layout="wide",
    initial_sidebar_state="collapsed",
)

THEME_OPTIONS = {
    "auto": "📱 Telefon",
    "light": "☀️ Jasny",
    "dark": "🌙 Ciemny",
}


def clean_html(markup: str) -> str:
    """Usuwa wcięcia i puste linie z bloków HTML, aby parser Markdown nigdy nie zamienił ich w blok kodu."""
    return "\n".join(line.strip() for line in markup.splitlines() if line.strip())


def render_html(markup: str) -> None:
    st.markdown(clean_html(markup), unsafe_allow_html=True)


@st.cache_data
def _load_logo_b64(filename: str) -> str:
    base_dir = Path(__file__).resolve().parent
    for candidate in (base_dir / filename, base_dir / "assets" / filename):
        if candidate.exists():
            return base64.b64encode(candidate.read_bytes()).decode("ascii")
    return ""


def init_state() -> None:
    init_device_storage_state()
    if "page" not in st.session_state:
        st.session_state.page = "badania"
    if "selected_exam" not in st.session_state or st.session_state.selected_exam not in EXAMS:
        st.session_state.selected_exam = next(iter(EXAMS))
    if "kb_selected_exam" not in st.session_state or st.session_state.kb_selected_exam not in EXAMS:
        st.session_state.kb_selected_exam = next(iter(EXAMS))
    if "theme_mode" not in st.session_state or st.session_state.theme_mode not in THEME_OPTIONS:
        st.session_state.theme_mode = "auto"
    if "comp_category" not in st.session_state or st.session_state.comp_category not in COMPARISON_CATEGORIES:
        st.session_state.comp_category = "all"
    if "confirm_delete_id" not in st.session_state:
        st.session_state.confirm_delete_id = None
    if "deleted_notice" not in st.session_state:
        st.session_state.deleted_notice = None
    if "selected_plan_exam_id" not in st.session_state:
        st.session_state.selected_plan_exam_id = None
    if "pending_exam_entry" not in st.session_state:
        st.session_state.pending_exam_entry = None
    if "pending_conflict_report" not in st.session_state:
        st.session_state.pending_conflict_report = None
    if "show_about_inline" not in st.session_state:
        st.session_state.show_about_inline = False
    if "show_author_inline" not in st.session_state:
        st.session_state.show_author_inline = False
    if "show_legal_inline" not in st.session_state:
        st.session_state.show_legal_inline = False
    if "facilities_exam_filter" not in st.session_state:
        st.session_state.facilities_exam_filter = "ALL"
    if "editing_exam_id" not in st.session_state:
        st.session_state.editing_exam_id = None
    if "manual_city_override" not in st.session_state:
        st.session_state.manual_city_override = ""
    if "show_loc_correction_inline" not in st.session_state:
        st.session_state.show_loc_correction_inline = False


def render_referral_box(exam_key: str) -> None:
    kb = KNOWLEDGE_BASE.get(exam_key)
    if not kb:
        return
    cls = "referral-box required" if kb["referral_level"] == "required" else "referral-box"
    icon = "📄" if kb["referral_level"] == "required" else "ℹ️"
    render_html(
        f"""
        <div class="{cls}">
            <div class="referral-head">{icon} {html.escape(kb['referral_short'])}</div>
            <div class="referral-text">{html.escape(kb['referral_details'])}</div>
        </div>
        """
    )


def render_doctor_notice() -> None:
    render_html(
        f"""
        <div class="doctor-notice">
            <strong>👨‍⚕️ Ważna zasada interpretacji wyników</strong>
            {html.escape(INTERPRETATION_NOTICE)}
        </div>
        """
    )


APP_TAGLINE = "Przewodnik pacjenta przed badaniami — przygotowanie krok po kroku, terminy i słownik opisów."


def render_logo() -> None:
    light_b64 = _load_logo_b64("logo_light.png")
    dark_b64 = _load_logo_b64("logo_dark.png")

    if light_b64 and dark_b64:
        render_html(
            f"""
            <div class="logo-header">
                <img class="logo-img logo-light" src="data:image/png;base64,{light_b64}" alt="DIAGNOPLAN by Pruszyński 2027" />
                <img class="logo-img logo-dark" src="data:image/png;base64,{dark_b64}" alt="DIAGNOPLAN by Pruszyński 2027" />
                <div class="logo-tagline">{html.escape(APP_TAGLINE)}</div>
            </div>
            """
        )
    else:
        render_html(
            f"""
            <div class="logo-header">
                <div style="font-size:28px; font-weight:800; letter-spacing:0.6px;">
                    DIAGNO<span style="color:var(--accent);">PLAN</span>
                </div>
                <div style="font-size:13px; color:var(--text-muted); margin-top:2px;">
                    by Pruszyński 2027
                </div>
                <div class="logo-tagline">{html.escape(APP_TAGLINE)}</div>
            </div>
            """
        )


def render_header(upcoming: list[dict]) -> None:
    render_logo()

    # Przełącznik motywu (domyślnie zgodny z motywem telefonu)
    with st.container():
        render_html('<div class="theme-grid-marker"></div>')
        for t_key, t_label in THEME_OPTIONS.items():
            if st.button(
                t_label,
                key=f"theme_btn_{t_key}",
                type="primary" if st.session_state.theme_mode == t_key else "secondary",
                use_container_width=True,
            ):
                if st.session_state.theme_mode != t_key:
                    st.session_state.theme_mode = t_key
                    mark_device_storage_dirty()
                    st.rerun()

    # Górna nawigacja:
    # Rząd 1: Badania | Terminy | Plan (3 równe kolumny)
    # Rząd 2: Gdzie wykonać badanie (placówki)
    # Rząd 3: Baza wiedzy o badaniach
    # Rząd 4: Baza porównań radiologicznych
    with st.container():
        render_html('<div class="nav-grid-marker"></div>')
        if st.button(
            "🩺 Badania",
            key="nav_badania",
            type="primary" if st.session_state.page in ("badania", "szczegoly") else "secondary",
            use_container_width=True,
        ):
            st.session_state.page = "badania"
            st.rerun()

        count_txt = f" ({len(st.session_state.saved_exams)})" if st.session_state.saved_exams else ""
        if st.button(
            f"📅 Terminy{count_txt}",
            key="nav_moje",
            type="primary" if st.session_state.page == "moje" else "secondary",
            use_container_width=True,
        ):
            st.session_state.page = "moje"
            st.rerun()

        if st.button(
            "🔔 Plan",
            key="nav_plan",
            type="primary" if st.session_state.page == "przypomnienia" else "secondary",
            use_container_width=True,
        ):
            st.session_state.page = "przypomnienia"
            st.rerun()

        if st.button(
            "📍 Gdzie wykonać badanie (placówki)",
            key="nav_placowki",
            type="primary" if st.session_state.page == "placowki" else "secondary",
            use_container_width=True,
        ):
            st.session_state.page = "placowki"
            st.rerun()

        if st.button(
            "📚 Baza wiedzy o badaniach",
            key="nav_wiedza",
            type="primary" if st.session_state.page in ("wiedza", "wiedza_szczegoly") else "secondary",
            use_container_width=True,
        ):
            st.session_state.page = "wiedza"
            st.rerun()

        if st.button(
            "🦉 Baza porównań radiologicznych",
            key="nav_porownania",
            type="primary" if st.session_state.page == "porownania" else "secondary",
            use_container_width=True,
        ):
            st.session_state.page = "porownania"
            st.rerun()

    render_html('<hr class="nav-divider">')

    if upcoming:
        nxt = upcoming[0]
        d_left = days_until(nxt["date"])
        msg, _ = get_daily_message(nxt["exam_key"], nxt["variant"], d_left)
        when_txt = "DZISIAJ" if d_left == 0 else ("JUTRO" if d_left == 1 else f"ZA {d_left} DNI")
        render_html(
            f"""
            <div class="ios-push">
                <div class="ios-push-top">
                    <span>🔔 NAJBLIŻSZE PRZYPOMNIENIE</span>
                    <span>Codziennie o {html.escape(nxt['reminder_time'])}</span>
                </div>
                <div class="ios-push-title">{html.escape(nxt['exam_short'])} ({when_txt}) – {html.escape(nxt['date'])} godz. {html.escape(nxt['time'])}</div>
                <div class="ios-push-body">{html.escape(msg)}</div>
            </div>
            """
        )


def _render_facility_card(
    fac: dict,
    highlight_exam: str | None = None,
    distance_km: int | None = None,
) -> None:
    card_cls = "facility-card rco" if fac["id"] == "rco_radom" else "facility-card"
    phone_digits = re.sub(r"[^0-9+]", "", fac.get("phone", ""))
    phone_html = (
        f'<a href="tel:{html.escape(phone_digits)}">{html.escape(fac["phone"])}</a>'
        if phone_digits
        else html.escape(fac.get("phone", ""))
    )

    exam_tags = []
    for ek in fac.get("exams", []):
        if ek in EXAMS:
            lbl = EXAMS[ek]["short"]
            if highlight_exam and ek == highlight_exam:
                exam_tags.insert(0, f'<span class="facility-tag" style="border-color:var(--accent); font-weight:800;">✓ {html.escape(lbl)}</span>')
            else:
                exam_tags.append(f'<span class="facility-tag">{html.escape(lbl)}</span>')

    sec_link_html = ""
    if fac.get("secondary_url"):
        sec_label = fac.get("secondary_label") or "Więcej informacji"
        sec_link_html = (
            f'<a class="facility-link-btn secondary" href="{html.escape(fac["secondary_url"], quote=True)}" '
            f'target="_blank" rel="noopener noreferrer">📋 {html.escape(sec_label)} ↗</a>'
        )

    note_html = (
        f'<div class="facility-note">{html.escape(fac["note"])}</div>'
        if fac.get("note")
        else ""
    )

    render_html(
        f"""
        <div class="{card_cls}">
            <div class="facility-head">
                <div class="facility-name">🏥 {html.escape(fac['name'])}</div>
                <div style="display:flex; gap:6px; align-items:center; flex-wrap:wrap;">
                    {f'<span class="dist-badge">📏 ok. {distance_km} km</span>' if distance_km is not None else ''}
                    <span class="badge">{html.escape(fac['group_badge'])}</span>
                </div>
            </div>
            <div class="facility-meta">
                📍 <strong>{html.escape(fac['city'])}</strong> — {html.escape(fac['address'])}
            </div>
            <div class="facility-meta">
                📞 Rejestracja: {phone_html} &nbsp;|&nbsp; 🕒 {html.escape(fac['hours'])}
            </div>
            {note_html}
            <div class="facility-tags">{"".join(exam_tags)}</div>
            <div class="facility-links">
                <a class="facility-link-btn" href="{html.escape(fac['url'], quote=True)}" target="_blank" rel="noopener noreferrer">
                    🌐 {html.escape(fac['url_label'])} ↗
                </a>
                {sec_link_html}
            </div>
        </div>
        """
    )


def _clear_manual_city_override(refresh_auto: bool = False) -> None:
    st.session_state.manual_city_override = ""
    st.session_state.show_loc_correction_inline = False
    if refresh_auto:
        request_device_location()


def _render_location_correction_modal_body(is_inline: bool = False) -> None:
    render_html(
        '<div class="loc-modal-desc">'
        'Wpisz swoją miejscowość (miasto lub wieś w Polsce) i kliknij <strong>Szukaj</strong>, '
        'a aplikacja od razu dobierze najbliższą placówkę.'
        '</div>'
    )

    current_override = st.session_state.get("manual_city_override", "")
    form_key = "loc_correction_inline_form" if is_inline else "loc_correction_modal_form"
    with st.form(form_key, clear_on_submit=False):
        city_val = st.text_input(
            "Twoja miejscowość",
            value=current_override,
            placeholder="np. Radom, Kielce, Płock, Lublin, Gliwice...",
        )
        submitted = st.form_submit_button("🔍 Szukaj", type="primary", use_container_width=True)

    if submitted:
        cleaned = city_val.strip()
        if not cleaned:
            st.warning("Wpisz nazwę swojej miejscowości, aby dobrać najbliższą placówkę.")
        else:
            has_direct = bool(search_facilities(city_query=cleaned))
            nearest_check = find_nearest_facilities(cleaned, exam_key=None, max_cities=1)
            if has_direct or nearest_check.get("resolved_city"):
                st.session_state.manual_city_override = cleaned
                st.session_state.show_loc_correction_inline = False
                st.rerun()
            else:
                st.warning(
                    f"Nie rozpoznano miejscowości „{cleaned}” na mapie Polski. "
                    "Sprawdź pisownię lub wpisz najbliższe większe miasto (np. powiatowe)."
                )

    if current_override:
        if st.button(
            "🎯 Wróć do automatycznej lokalizacji",
            key="loc_modal_reset_auto_inline" if is_inline else "loc_modal_reset_auto",
            use_container_width=True,
        ):
            _clear_manual_city_override(refresh_auto=(st.session_state.get("detected_location") is None))
            st.rerun()

    if is_inline:
        if st.button("Zamknij", key="loc_modal_close_inline", use_container_width=True):
            st.session_state.show_loc_correction_inline = False
            st.rerun()


_LOC_DIALOG_DECORATOR = getattr(st, "dialog", None) or getattr(st, "experimental_dialog", None)

if _LOC_DIALOG_DECORATOR is not None:

    @_LOC_DIALOG_DECORATOR("📍 Wpisz swoją lokalizację")
    def open_location_correction_dialog() -> None:
        _render_location_correction_modal_body(is_inline=False)

else:

    def open_location_correction_dialog() -> None:
        st.session_state.show_loc_correction_inline = True
        st.rerun()


def _render_location_fix_tile(key_prefix: str) -> None:
    """
    Zgrabny kafelek „📍 Błędna lokalizacja? Kliknij”, który otwiera wyskakujące okno
    do wpisania własnej miejscowości i dobrania najbliższej placówki.
    """
    has_manual = bool(st.session_state.get("manual_city_override", "").strip())
    tile_label = (
        "✏️ Zmień wpisaną lokalizację"
        if has_manual
        else "📍 Błędna lokalizacja? Kliknij"
    )
    with st.container():
        render_html('<div class="location-fix-tile-marker"></div>')
        if st.button(tile_label, key=f"loc_fix_tile_{key_prefix}"):
            open_location_correction_dialog()

    if _LOC_DIALOG_DECORATOR is None and st.session_state.get("show_loc_correction_inline"):
        with st.container(border=True):
            _render_location_correction_modal_body(is_inline=True)


def _render_manual_correction_results(
    city_query: str,
    exam_key: str | None = None,
    allow_pick_for_exam: str | None = None,
    key_prefix: str = "page",
) -> bool:
    """Wyświetla placówki dla ręcznie skorygowanej miejscowości (lub najbliższą placówkę z odległością w km)."""
    exam_txt = f" dla badania <strong>{html.escape(EXAMS[exam_key]['short'])}</strong>" if exam_key else ""
    matches = search_facilities(city_query=city_query, exam_key=exam_key)

    if matches:
        render_html(
            f"""
            <div class="geo-banner manual">
                <div class="geo-head">✏️ Korekta lokalizacji: {html.escape(city_query)}</div>
                <div>Pokazujemy placówki{exam_txt} w wybranej miejscowości ({len(matches)}).</div>
            </div>
            """
        )
        _render_location_fix_tile(key_prefix=key_prefix)

        for fac in matches:
            _render_facility_card(fac, highlight_exam=exam_key)
            if allow_pick_for_exam:
                if st.button(
                    f"➕ Wybierz „{fac['name']}” do formularza poniżej",
                    key=f"pick_man_ex_{allow_pick_for_exam}_{fac['id']}",
                    use_container_width=True,
                ):
                    st.session_state[f"prefill_clinic_{allow_pick_for_exam}"] = fac["name"]
                    st.rerun()
        return True

    # Brak placówki w dokładnie tym mieście -> znajdź najbliższą na mapie Polski
    nearest_res = find_nearest_facilities(city_query, exam_key=exam_key, max_cities=3)
    resolved_city = nearest_res.get("resolved_city")
    primary = nearest_res.get("nearest_primary", [])
    others = nearest_res.get("nearest_other", [])

    if resolved_city and primary:
        top_fac = primary[0]
        dist_km = top_fac.get("distance_km", 0)
        dist_txt = f"ok. {dist_km} km w linii prostej" if dist_km > 0 else "w bezpośrednim sąsiedztwie"
        render_html(
            f"""
            <div class="geo-banner manual">
                <div class="geo-head">✏️ Korekta lokalizacji: {html.escape(resolved_city)}</div>
                <div>
                    Nie mamy placówki{exam_txt} w tej miejscowości — najbliżej znajduje się
                    <strong>{html.escape(top_fac['city'])}</strong> ({dist_txt}).
                </div>
            </div>
            """
        )
        _render_location_fix_tile(key_prefix=key_prefix)

        for fac in primary:
            _render_facility_card(fac, highlight_exam=exam_key, distance_km=fac.get("distance_km"))
            if allow_pick_for_exam:
                if st.button(
                    f"➕ Wybierz „{fac['name']}” do formularza poniżej",
                    key=f"pick_man_near_p_{allow_pick_for_exam}_{fac['id']}",
                    use_container_width=True,
                ):
                    st.session_state[f"prefill_clinic_{allow_pick_for_exam}"] = fac["name"]
                    st.rerun()

        if others:
            render_html('<div class="nearest-subhead">Kolejne najbliższe lokalizacje w bazie:</div>')
            for fac in others:
                _render_facility_card(fac, highlight_exam=exam_key, distance_km=fac.get("distance_km"))
                if allow_pick_for_exam:
                    if st.button(
                        f"➕ Wybierz „{fac['name']}” do formularza poniżej",
                        key=f"pick_man_near_o_{allow_pick_for_exam}_{fac['id']}",
                        use_container_width=True,
                    ):
                        st.session_state[f"prefill_clinic_{allow_pick_for_exam}"] = fac["name"]
                        st.rerun()
        return True

    render_html(
        f"""
        <div class="geo-status-pill warn">
            ⚠️ <strong>Nie rozpoznano miejscowości „{html.escape(city_query)}”</strong> — sprawdź pisownię
            lub wpisz najbliższe większe miasto (np. miasto powiatowe).
        </div>
        """
    )
    _render_location_fix_tile(key_prefix=key_prefix)
    return False


def _render_detected_location_suggestion(
    exam_key: str | None = None,
    allow_pick_for_exam: str | None = None,
    key_prefix: str = "page",
) -> bool:
    """
    Wyświetla automatycznie wykrytą lokalizację (GPS lub sieć IP) wraz z kompaktowym paskiem korekty,
    albo wynik ręcznej korekty, jeśli użytkownik poprawił miasto.
    Zwraca True, jeśli udało się wyświetlić dopasowane placówki.
    """
    manual_city = st.session_state.get("manual_city_override", "").strip()
    if manual_city:
        return _render_manual_correction_results(
            city_query=manual_city,
            exam_key=exam_key,
            allow_pick_for_exam=allow_pick_for_exam,
            key_prefix=key_prefix,
        )

    loc_status = st.session_state.get("locate_status", "pending")
    det = st.session_state.get("detected_location")

    if not det:
        if loc_status == "pending":
            render_html(
                '<div class="geo-status-pill">⏳ <strong>Automatycznie wykrywam Twoją lokalizację...</strong> '
                'Za chwilę wyświetlimy najbliższe placówki.</div>'
            )
            _render_location_fix_tile(key_prefix=key_prefix)
            return False
        if loc_status == "failed":
            render_html(
                '<div class="geo-status-pill warn">⚠️ <strong>Nie udało się automatycznie ustalić lokalizacji</strong> '
                '(przeglądarka lub blokada reklam mogła ją ograniczyć). Kliknij kafelek poniżej, aby wpisać swoje miasto.</div>'
            )
            _render_location_fix_tile(key_prefix=key_prefix)
            return False
        _render_location_fix_tile(key_prefix=key_prefix)
        return False

    if not det.get("in_poland", True):
        render_html(
            '<div class="geo-status-pill warn">🌍 <strong>Wykryto lokalizację spoza Polski</strong> '
            '(np. aktywny VPN lub iCloud Private Relay). Kliknij kafelek poniżej, aby wpisać swoje miasto w Polsce.</div>'
        )
        _render_location_fix_tile(key_prefix=key_prefix)
        return False

    res = find_nearest_facilities_by_coords(
        det["lat"],
        det["lon"],
        exam_key=exam_key,
        location_label=det.get("city", ""),
        max_cities=3,
    )
    resolved_city = res.get("resolved_city") or "Twoja okolica"
    primary = res.get("nearest_primary", [])
    others = res.get("nearest_other", [])
    in_city = bool(res.get("in_city", False))

    if not primary:
        _render_location_fix_tile(key_prefix=key_prefix)
        return False

    top_fac = primary[0]
    dist_km = top_fac.get("distance_km", 0)
    is_gps = det.get("source") == "gps"
    exam_txt = f" dla badania <strong>{html.escape(EXAMS[exam_key]['short'])}</strong>" if exam_key else ""

    if is_gps:
        head = f"🎯 Automatycznie wykryto lokalizację (GPS): {html.escape(resolved_city)}"
        if in_city:
            body = f"W Twoim mieście (<strong>{html.escape(top_fac['city'])}</strong>) znajduje się placówka{exam_txt}."
        else:
            body = (
                f"Najbliższa placówka{exam_txt} znajduje się w mieście <strong>{html.escape(top_fac['city'])}</strong> "
                f"(ok. {dist_km} km w linii prostej)."
            )
        banner_cls = "geo-banner"
    else:
        head = f"📡 Automatycznie wykryto lokalizację: {html.escape(resolved_city)}"
        if in_city:
            body = (
                f"Na podstawie wykrytej lokalizacji sieciowej proponujemy placówkę{exam_txt} "
                f"w mieście <strong>{html.escape(top_fac['city'])}</strong>."
            )
        else:
            body = (
                f"Najbliższa placówka{exam_txt} względem wykrytej lokalizacji znajduje się w mieście "
                f"<strong>{html.escape(top_fac['city'])}</strong> (ok. {dist_km} km w linii prostej)."
            )
        banner_cls = "geo-banner approx"

    render_html(
        f"""
        <div class="{banner_cls}">
            <div class="geo-head">{head}</div>
            <div>{body}</div>
        </div>
        """
    )

    # Kompaktowy pasek korekty tuż pod banerem automatycznej lokalizacji
    _render_location_fix_tile(key_prefix=key_prefix)

    for fac in primary:
        _render_facility_card(
            fac,
            highlight_exam=exam_key,
            distance_km=None if (in_city and fac.get("distance_km", 99) <= 5) else fac.get("distance_km"),
        )
        if allow_pick_for_exam:
            if st.button(
                f"➕ Wybierz „{fac['name']}” do formularza poniżej",
                key=f"pick_geo_prim_{allow_pick_for_exam}_{fac['id']}",
                use_container_width=True,
            ):
                st.session_state[f"prefill_clinic_{allow_pick_for_exam}"] = fac["name"]
                st.rerun()

    if others:
        render_html('<div class="nearest-subhead">Kolejne najbliższe lokalizacje w bazie:</div>')
        for fac in others:
            _render_facility_card(fac, highlight_exam=exam_key, distance_km=fac.get("distance_km"))
            if allow_pick_for_exam:
                if st.button(
                    f"➕ Wybierz „{fac['name']}” do formularza poniżej",
                    key=f"pick_geo_oth_{allow_pick_for_exam}_{fac['id']}",
                    use_container_width=True,
                ):
                    st.session_state[f"prefill_clinic_{allow_pick_for_exam}"] = fac["name"]
                    st.rerun()

    return True


def render_facilities_finder() -> None:
    st.markdown("#### 📍 Gdzie wykonać badanie?")
    st.caption(
        "Aplikacja automatycznie wykrywa Twoją lokalizację i dobiera najbliższe placówki "
        "(Radomskie Centrum Onkologii, POLMED Diagnostyka oraz Centra Medyczne POLMED)."
    )

    exam_keys = ["ALL"] + list(EXAMS.keys())
    cur_exam_filter = st.session_state.facilities_exam_filter
    if cur_exam_filter not in exam_keys:
        cur_exam_filter = "ALL"
    chosen_exam = st.selectbox(
        "Filtruj po badaniu (opcjonalnie):",
        exam_keys,
        index=exam_keys.index(cur_exam_filter),
        format_func=lambda k: "Wszystkie badania" if k == "ALL" else EXAMS[k]["short"],
        key="fac_page_exam_select",
    )
    st.session_state.facilities_exam_filter = chosen_exam

    exam_filter_val = None if chosen_exam == "ALL" else chosen_exam
    avail_cities = get_available_cities(exam_filter_val)

    with st.container():
        render_html('<div class="locate-row-marker"></div>')
        if st.session_state.get("manual_city_override"):
            if st.button("🎯 Wróć do automatycznej lokalizacji", key="fac_page_back_auto_btn"):
                _clear_manual_city_override(refresh_auto=(st.session_state.get("detected_location") is None))
                st.rerun()
        else:
            if st.button("🔄 Odśwież lokalizację", key="fac_page_locate_btn"):
                _clear_manual_city_override(refresh_auto=True)
                st.rerun()

    if avail_cities:
        render_html(
            f'<div class="facility-cities-hint"><strong>Miejscowości w bazie ({len(avail_cities)}):</strong> '
            f'{html.escape(", ".join(avail_cities))}</div>'
        )
    else:
        render_html(
            '<div class="oled-card">Dla wybranego badania nie ma jeszcze przypisanej placówki w lokalnej bazie. '
            'Sprawdź aktualną dostępność na stronach <a href="https://onkologiaradom.pl/" target="_blank" rel="noopener noreferrer">onkologiaradom.pl</a> '
            'lub <a href="https://polmed.pl/placowki/?typ=diagnostics" target="_blank" rel="noopener noreferrer">polmed.pl/placowki</a>.</div>'
        )
        return

    shown_geo = _render_detected_location_suggestion(
        exam_key=exam_filter_val,
        allow_pick_for_exam=None,
        key_prefix="page",
    )

    all_matches = search_facilities(city_query="", exam_key=exam_filter_val)
    if shown_geo:
        with st.expander(f"📋 Pokaż wszystkie placówki w bazie ({len(all_matches)})", expanded=False):
            for fac in all_matches:
                _render_facility_card(fac, highlight_exam=exam_filter_val)
    else:
        st.caption(f"Wszystkie placówki w bazie: {len(all_matches)}")
        for fac in all_matches:
            _render_facility_card(fac, highlight_exam=exam_filter_val)


def render_exams_grid() -> None:
    st.markdown("#### Wybierz zaplanowane badanie")

    with st.container():
        render_html('<div class="exam-grid-marker"></div>')
        for key, item in EXAMS.items():
            if st.button(item["short"], key=f"tile_{key}", use_container_width=True):
                st.session_state.selected_exam = key
                st.session_state.page = "szczegoly"
                st.rerun()

    render_html(
        """
        <div class="oled-card" style="margin-top: 16px;">
            <h4>Jak korzystać z DiagnoPlanu?</h4>
            <ul>
                <li>Wybierz badanie z kafelków powyżej, sprawdź czy potrzebujesz skierowania oraz dopasuj opcję (np. z kontrastem / bez kontrastu).</li>
                <li>Przejrzyj przygotowanie krok po kroku i wpisz termin, aby wygenerować codzienne przypomnienia i plik do kalendarza (<code>.ics</code>).</li>
                <li>Chcesz dowiedzieć się, na czym polega badanie albo rozszyfrować pojęcia z opisu? Zajrzyj do zakładek <strong>📚 Baza wiedzy o badaniach</strong> oraz <strong>🦉 Baza porównań radiologicznych</strong>.</li>
            </ul>
        </div>
        """
    )


def _commit_new_exam(entry: dict) -> None:
    st.session_state.saved_exams.append(entry)
    st.session_state.saved_exams = sort_exams_by_date(st.session_state.saved_exams)
    st.session_state.deleted_notice = None
    st.session_state.confirm_delete_id = None
    st.session_state.pending_exam_entry = None
    st.session_state.pending_conflict_report = None
    mark_device_storage_dirty()
    st.session_state.page = "moje"


def _render_conflict_dialog_body() -> None:
    entry = st.session_state.get("pending_exam_entry")
    report = st.session_state.get("pending_conflict_report")
    if not entry or not report:
        return

    dt_new = datetime.strptime(entry["date"], "%Y-%m-%d").date()
    date_pl = dt_new.strftime("%d.%m.%Y")

    # Podsumowanie już zapisanych badań w tym dniu (jeśli są)
    if report["day_summary"]:
        rows_html = []
        for item in report["day_summary"]:
            contrast_tag = " • 💧 kontrast" if item["has_contrast"] else ""
            rows_html.append(
                f'<div class="conflict-day-item">'
                f'<span><strong>{html.escape(item["exam_short"])}</strong> ({html.escape(item["variant"])}{contrast_tag})</span>'
                f'<span>🕒 {html.escape(item["time"])}–{html.escape(item["end_time"])}</span>'
                f'</div>'
            )
        render_html(
            f"""
            <div class="conflict-day-box">
                <div class="conflict-day-title">📅 Już zapisane badania w dniu {date_pl}</div>
                {"".join(rows_html)}
                <div class="conflict-day-item" style="color:var(--accent-text);">
                    <span><strong>+ Nowe: {html.escape(entry['exam_short'])}</strong> ({html.escape(entry['variant'])})</span>
                    <span>🕒 {html.escape(entry['time'])} (ok. {html.escape(report['new_duration_label'])})</span>
                </div>
            </div>
            """
        )

    # Lista wykrytych kolizji i ostrzeżeń
    for w in report["warnings"]:
        sev_cls = "high" if w["severity"] == "high" else "medium"
        ico = "🚨" if w["severity"] == "high" else "⚠️"
        sug_html = (
            f'<div class="conflict-card-sug">💡 {html.escape(w["suggestion"])}</div>'
            if w.get("suggestion")
            else ""
        )
        render_html(
            f"""
            <div class="conflict-card {sev_cls}">
                <div class="conflict-card-title">{ico} {html.escape(w['title'])}</div>
                <div class="conflict-card-reason">{html.escape(w['reason'])}</div>
                {sug_html}
            </div>
            """
        )

    if report["has_contrast_issue"]:
        q_txt = "Zalecamy zmianę terminu ze względu na bezpieczeństwo nerek. Co chcesz zrobić?"
    elif report["has_high"]:
        q_txt = "Wykryto istotną kolizję terminu lub przygotowania. Co chcesz zrobić?"
    else:
        q_txt = "Czy na pewno chcesz zapisać kolejne badanie w tym samym dniu?"
    render_html(f'<div class="conflict-question">{q_txt}</div>')

    with st.container():
        render_html('<div class="conflict-actions-marker"></div>')

        # Opcja 1: Bezpieczna godzina tego samego dnia (tylko gdy to czysta kolizja czasowa bez przeciwwskazań do łączenia w tym dniu)
        if report.get("suggested_time"):
            sug_t = report["suggested_time"]
            if st.button(
                f"🕒 Zapisz tego samego dnia ({date_pl}) o bezpiecznej godz. {sug_t}",
                key="conflict_accept_same_day_time",
                type="primary",
                use_container_width=True,
            ):
                updated = dict(entry)
                updated["time"] = sug_t
                _commit_new_exam(updated)
                st.rerun()

        # Opcja 2: Sugerowany inny wolny dzień (np. +2 dni przy kontraście/izotopie)
        if report.get("suggested_date"):
            sug_d_str = report["suggested_date"]
            sug_d_pl = datetime.strptime(sug_d_str, "%Y-%m-%d").strftime("%d.%m.%Y")
            btn_type = "primary" if not report.get("suggested_time") else "secondary"
            if st.button(
                f"📅 Zmień termin na sugerowany: {sug_d_pl} o godz. {entry['time']}",
                key="conflict_accept_new_date",
                type=btn_type,
                use_container_width=True,
            ):
                updated = dict(entry)
                updated["date"] = sug_d_str
                _commit_new_exam(updated)
                st.rerun()

        # Opcja 3: Wróć do formularza i zmień ręcznie
        if st.button(
            "✏️ Wróć i wybierz inną datę / godzinę ręcznie",
            key="conflict_cancel_back",
            use_container_width=True,
        ):
            st.session_state.pending_exam_entry = None
            st.session_state.pending_conflict_report = None
            st.rerun()

        # Opcja 4: Zapisz mimo ostrzeżenia
        if st.button(
            "⚠️ Mimo ostrzeżenia, zapisz wybrany termin",
            key="conflict_force_save",
            use_container_width=True,
        ):
            _commit_new_exam(dict(entry))
            st.rerun()


_CONFLICT_DIALOG_DECORATOR = getattr(st, "dialog", None) or getattr(st, "experimental_dialog", None)

if _CONFLICT_DIALOG_DECORATOR is not None:

    @_CONFLICT_DIALOG_DECORATOR("⚠️ Sprawdź termin — wykryto kolizję lub kilka badań")
    def open_conflict_dialog() -> None:
        _render_conflict_dialog_body()

else:

    def open_conflict_dialog() -> None:
        st.rerun()


_EMBEDDED_DEJAVU_REG_ZLIB_B64 = (
    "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"
    "24vnodNoNeVID7Qen4ZxNaDf0Dw6gJQAHEgmRdD/o9DWCbh+LWBFxJ/GClJJPJyD3sO9RmrvwbQtf1p73UAlcOcBaJNQJ9hFJ9yF"
    "UWwLPoQbhRWoGp2kj9PJ9Cyezzm5rVwPVO6hAC2AaOY0XsuuEYrwDBg7exWz1sk0rgDXoO+5AnEktH2YjQjuuYs8AiMqQvugTBPM"
    "MKZMPJ8uhJ6yb4PRCbEXlwDXQwviLBg1gtguFY2HT8VoB9qJ2tJKVA4taeMV0vnf4Moq7iKMuRwvIb+hE7QrikVF3HWgNcAhVKnB"
    "ggh4PYoWAP82kCRaRMvpUfoLl82N4+Zz67i3uFO8D9+XPy64hVeEJnGMuF1ySCXSeumITGSnnC8fUxbqBF2+bpvumt5X/5B+pf4j"
    "/XeGYEOt4Qtjf+NrxmumGNPLZj/zSvNxi9HygvUx65s2o22Crcr2ka3RbrQ77b3tFx1tHdMd9T7tfGb6/Ms3wDfHt8T3dz+H33N+"
    "O/2p/8P+1f5fBZQGHArkAyuDtgaPD+kf8m6oM7RjaG3oL6G/hGWGVYfdDi+L8IvIjLjgzHQej+wYuSHy/cjPXdNcVa6vooxRw6Pe"
    "j/o2OjN6XPQL0Tuiv44JiZkfUxGzOebd2PaxnWJ7xubHTo1dHNcmblXca3Fvxb0fdzzuX3H/jvstXoz3i58VvzK+On57/IfxX8f/"
    "3GZgm5/bNLeV24a1zWzbve1L7YLbJbR7qN3D7ca0m9duY0JJwqKEVQmvJexKOJzwecL5hOsJdxK/SryUeD3xz/Zy+9D2qe1HJQUn"
    "xSQlJ3VJeiypKOndpONJF5N+TdYlByZHJycnZyf3Th6ePC55avKc5OXJ65NrkvcnH05xpiSkuFMeThmZ8nTKzJTSlOUpr6XUpXyS"
    "cjblasp/UrlUc2pQakxqduqI1E2p11PvpJnTwtOS0rqkDUgrSHsqbV7atrS9aQ1p59J+TPsznU+flb4wfXP62+kfpX+a/k16Ywe+"
    "Q06Hlzqs67C9Q12H+g5nO9zo0JTRPaMioyZjb8ZnGRcyfsj4vWNux687ftfx547NmXJmQGa7zI6Z3TKHZI7PfC5zTubKzNczd2bu"
    "z/wi81JWZNbkrNKsVVk7sj7IOpV1JevnTqSTsVNAp6hOSZ26dBrQaXSnqZ1KOy3v9EqnbZ32dzrW6XxnuXNm5y6dJ3Ve3/lStn92"
    "z+yt2f9yI3eyO9c9BF4T3HPdG9z73P9+yO+h3IeKHlr60Mc5JCcqZ3uX0i4NXX7qmtt1fdffuvXtNrrbpm57u93Jzc1dnLs1993c"
    "z3N/zL3d3bd7dPeU7t26D+o+qvuU7ku67+l+qvvF7k09Ynrk9Bjco7DH5B7f9+R6unt+0Sux9/Lep3rf6jO9T02f831T+i7uW913"
    "Zz/ffoX9jvcP7f9U/4/yLHkP5T2hRRVFaiVXxG+CqEJEAW49dxsJt7HElxAOJdSfamyPzKcaTzUm2izhFle4JbyIQ01TaGDTFbVS"
    "NP7xyzMQqROwutAQfxrakFGq2ySiedwcIok8pmDtFHNT71rdgCF7ILg52GFoVmNSRkZ7lHC56Xgi3o10YTrAHMNdyQ6nJdlCnRSn"
    "NjQ02Dc6VJU/3TxZXYdHs8YP0xryvXYHEeW4TTx+kUNzJI4XEE84id3BOqB3rW3AY3Abwm7TdI51/SbcLRG7TYmyW86TC+RJcrX8"
    "gSwOxxYnjMdpwRNrSGQN3Og0iWcF7rQeIcGXPwB3CkUF7vaBOlQmcsEy728gZb42k8MSGhIUGODr47DbrBaz0aCXpZZAJEDxE8LM"
    "Tcd92fhAYLKasth7fVJjUlKi26LDOqLT6wx2LsASYLWHSng4DqfhlIbbkmm4I1wrTptWUsO1wvmq5wdgV9exOHJc9RjcQX31EdxZ"
    "XTe2eox6dsyrY9XDuGCAegCPK6Lz1Z20TB2BN6gj1qo716gj8XpW1uB+a/EGFjnWqCe5CYIdhaMYlID2uwdGEEWnROOoGKLTKcE4"
    "JIgkxCYEktjYhBybxRyhBMZyvoIcF84T31IfoZS3OANe8lloRnEv8eA9JR8lRIwNsALLI8wyxWKUZOCFRMYJmfGaZ0zoXasHrpgH"
    "PNa71qSxhkduJgE3fbOafLNuXm5kctBYf+pyY1K9+br5usWaYcmwWH2hZCRCmCWauR9Fs/FHi29Ga8X9ODQCO2lUVHSqj4+vJSoq"
    "NSUtPTXZAQcOOGnxAc4IIrUIgsMO36elpaZEkV2FeNwX44s+n3j+2NfHC4fvePTRtx6/9OWlLwufnTn5YsmcYvUkbkvatt3lfgjj"
    "jyO3V762z/jDNS408K24dpw60LmratshE4Tdaw3jhwwqOK32tzw9bMhYBMOZfOeSGAs+VYd8kRNFA35Y6E6LNLmiXFGm6MjoHLRc"
    "H7K83RK/5ZHCcv2SKOvimMhlKdHhgS6ZGhxG2WAKN8QbAw2m9roUD+mYqjzG6AZvdvZmZG8GjXrtGU3rG282mq//dp0RCuTMfDnp"
    "ZtZl7Yz5uodm/I+sAJUiGAmSkxgFopMYWZwRjFr3nnclY6ftnu/4zwePGjV44KhRA9fvff+V6r3vN60aNGrk4MGjCmn76qZh1aHr"
    "972/YcOevWTZyhfnVlTMnVdRcu7998+efX/fWTKiYu6LK1e+OKey5M//CIaz7+//+uy+veeY9s65c4lXgUoySsQn3JUGbNSXWqwW"
    "Xamis1otcimSHT4OEQtSKXCPYIpLg0OCUamMQkKCw0JJeIhFsSmgctTPbrEpokQE2WKzKQQTijxfET8HfGNnZ3OsOpkKSAmhMQ6j"
    "EBMtVPjFV0SvjFzmt9hoU9rpjDJqZ3VEG0NoO2t0uNFiAo2zBprbm5tAEk81mo94SAuSyISRqfKRy799B9Q1H2Hy6cv+WwnNe4Ty"
    "vur+c9JfJJidaT07NGKnKQnj4e6doo6PkGODUBAOJb66OBSHo6wdUYq1qy4fDcXDlIHWYQHDQocmjgkpRuvQWryGrJIqdCscFT4V"
    "EWvahso6WS9Z9NH6GD8SKPvr/PX+liB7kMMnODQpGkXjWNlpjbPF2WMcCUmZcoo1w5ad1EvuY+/tyPXvnzQID5OH6gdah9oeD30i"
    "abx+nKUgaSqeoZ9pWYFW4FWkgq8Sq6QN0lp5nW6tfmlSdVJtUsZwNBwLXllKxzgtLT1ZICJ2RgsgTYjppaadyUmaajo1scO/PDbw"
    "VPUTW3qqxbgpM0fYqx87HPs2lY+9PO9n9dPS0sSkf9U9unng4PVdx83LpM6HXx2y/KNsNylv/mNowzMvquoL6qUVQwdj21ezL47K"
    "npW18XBk5O6E9hOHJI9BmHkJPFHzEuluBb+I5nDMPXB/4x4059AIrsHg5vP4An4Sv5Sv5gXNMYBT8HgEaLFW/YUUC1ZkgBZNwmq0"
    "ymgQEbUKyKYYzedYk9Ci4rF1Ju0zs3CXkxotzMmBSCVigTjsVl9nFElNsaaT4tK58+ZXV1asXCVYv1M7X72qZl75AR/55gKub4T7"
    "bYL7TdTuFwp+lN1PxEhn5WwSgvtl3bzbri3Zx+qwE9GZZk1NIZugyYrK6vnz5gnWRjXrwjdqxx+u4MNXr+KPoNVOpBc9BPpnQf3c"
    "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"
    "o6QlnP4Mxw4I1011JpcOVol5zF8FUXoaWxgsfTOKtzuduUmOXKfDzu3UqQWN9uZTA9MiwYzIXckFTmdB/6UD8Bv+2hkFg/2h/InT"
    "xhSEM3oFMqQ2K4ullSbcYH18I39HuktIYYoLCxoeN/Xz9MOMd4GI87T5Tle+05nvcuZrybtZ1nFF2Ad9xAE3lyKUhXGSh37gUKHd"
    "bvP5MEnYBKsDfzgYxl4chIcUMoiOg30kn2koVOIgGaxLhKnSFenKWmyLZknfSlcexzZW/YfeOb/GNiZY8PLUKb+cgk3RUdgyZc/h"
    "l3sVYGw96Sn9NBxqX7myvehbtqz9uN9PP9lPcl3Z7e8N7l8+dOjygSq2uP1DYVDT0KHl/QezpeZUY8Hzz+NB0lvPw3IbJLIQ4E8h"
    "I3KjAlQCb3gqaoExuR+9iU6gU+hz9A36K7xz+dXIDwGvSvQH4Jno7l8hsJs/SxCTHIXUoQM4IyAEAFqEcpoqlSp5coY+B2XNcJFV"
    "uSbQZLuDL5Htu3b4hBFMaguiQ7kgPOMT5DEfoPv7dOiXxP5Cu7xfxgNUFDvIZ5KD0FRcotBAt1RscpsUCmrSb3CP/qU0ijSPK6nD"
    "Pm3NtNkyrTby+VXF0OZQlspRpVLPeNaAvxYMz81Qq6ocqqyi5qF3MkxpUdGCgl6Fhb2ChQUMkx8Khnr1KsxnXUahYsiKYj9UVGtn"
    "RdtwxtLy/ksydtax3GKPztf7Mfx4iVfnXiIs3Ikz+vSNDCjrk7FjodDo1nqLH3+s2Kf11HNsHZOVkl/QK1SQnzKuauw9Zf0zMr1e"
    "Xtqi5r0Zvoz+926ZoVVXJan9xQ8MqRDUpaFQKS7l1WX9fRm+P/QvU/OejMzqseOS8wuKQvn5yVVs2JoJHGmD//ZM62fh0jlj+/ot"
    "hgBXWj1lSnUpFzBYAn3Gzin9RSA7EPBn5wxPT01NTk5NTe/dp7R3empacnIaXJf2wbrqqeHSWeP6BqyGbMyrmf3vvLOf6cP0tqXk"
    "95/VgJfM6J+XYith++ydPmPG9L19uRJbcl75jKUNM8sLkm29mZE7xldXj9/hyc01udIsNrttcCQyGP5Y0nr05nG20QpUzCoNT/mp"
    "PyebBIf9YfAAAmfrk+YaMNhus+XnerdPnDRp4nYvjDqYgIX3+dMgo/SwHifrixAokAEfchA9EomFdsaXwRZbb+FhtkVkM358WaVm"
    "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"
)

_EMBEDDED_DEJAVU_BLD_ZLIB_B64 = (
    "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"
    "drf5vM2/2vzUpi61TerR1AupV9NImj3Nm1aWNietIu3NtE/TjqedT/s17Wa6lG5Lj05PTs9J75LeP314eln6rPTj6b8FdAFXIDGQ"
    "GQgG+gQKA5MDswKPB5YEXg28EdgW+ChwMHA88HOGmjEgY03GuxkfZxzP+DHjz0w105HpzUzP7Jc5OnNa5uOZyzPXZW7NMmfFZ3XL"
    "GpI1Nqss65msl7PWZF3JLsi+N3tU9qTsh7Ify34+e2X29znpOQNyJuY8lvNKzvqcd9qa277ednPb99rub3u47Ym2F9pebXszV8q1"
    "5kblJuVm5XbK7ZtbmFuaOzt3a25dniXPk9c27568CXkz8hbkVeRtyNuR93HeV3nf5V3Jo/lqfkR+Qn4gv0N+r/zB+ffnL8nfm/9p"
    "/v9pF9NuWrud7X5sP6f9+vb723/Z/vv219tf72DoENehS4cxHZZ1+LxDXcfWHUd0nN9xfcdPO/47ODH4RfByp66dVnW61rl357Gd"
    "N3be3flWlzZdhneZ1mVel2e7cl09XYd2vdCtQ/dF3Q92/0/BwwWbC04XXO0h9UjscW+Pn3rae/bsubDngZ4/9jIxCUqX8yXCBvBe"
    "JRS9G1wBxhgijt+BZWERx6PU6pradGSuqa2pTbNZfBa/z+Ir4VH9dBJRf5Eul4w3fntQTGLyNRpOT4MsEpCCooMm8py4GJXLPJEw"
    "JyLVXNOuNpCbm45SL9TXpmGfhfgIVOcDgTchg9IMPIFWCMcaPqGj8LqGQ3QVk8WfkM1kAtTI+hYVNAn4eZ7FOHmO50Uim+vrT7Ou"
    "XYOKwYyJ1Q4y4fLBy1APiEWWWC2LYTxJwl4UgaJR72C6W8AvRbokm0n3UpRDIWiJxRAd5YmMCA9zOW1Wi9lkNOhVRQ75sOGi3Wuu"
    "OeRi/W53IVDTDtpqPKdh4rNlEJ/Dp6VYm5ayfFrCUEiWFGH5/jP3Ywfd0Q1H0sqiM0X0RtHZIvoT7tGdXsQDi/AAeqM7AHovnY8X"
    "0vnH6JXjdCGez9JxbD2GFzZspldYfGENPSqIoh3FolYoHU0PdoxURX9EmMVlj9N5kvkwUWkdywnLxWWtXcvDlkUstdpbL0WcLhF7"
    "UpFgFBPjLAq4eskRNoJSRZc3YK6prq9xtat3taupr7ZYc+EfRlhdC8XXas2/X7HkwmF15YYeWXNz03AsiY9PsDidLktCfHxWZnZO"
    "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"
    "MKJ//xcfh14n"
)

def _materialize_embedded_font(b64_zlib: str, filename: str) -> Path | None:
    """Rozpakowuje wbudowaną czcionkę DejaVuSans (z polskimi znakami) do katalogu tymczasowego."""
    import tempfile
    import zlib

    try:
        out_path = Path(tempfile.gettempdir()) / filename
        if not out_path.exists() or out_path.stat().st_size < 10000:
            raw = zlib.decompress(base64.b64decode(b64_zlib))
            out_path.write_bytes(raw)
        return out_path
    except Exception:
        return None


def _ensure_polish_pdf_fonts() -> tuple[str, str]:
    """
    Rejestruje czcionkę TrueType DejaVuSans z pełnym wsparciem polskich znaków
    (ą, ć, ę, ł, ń, ó, ś, ź, ż) w ReportLab oraz wiąże rodzinę czcionek dla tagów <b>...</b>.
    Priorytet:
    1) Pliki w assets/fonts/ lub obok app.py
    2) Czcionki systemowe (Linux / Streamlit Cloud / macOS)
    3) Wbudowana w app.py czcionka DejaVuSans (zawsze dostępna, nawet jeśli wgrasz samo app.py)
    """
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.pdfmetrics import registerFontFamily
    from reportlab.pdfbase.ttfonts import TTFont

    base_dir = Path(__file__).resolve().parent
    reg_candidates = [
        base_dir / "assets" / "fonts" / "DejaVuSans.ttf",
        base_dir / "fonts" / "DejaVuSans.ttf",
        base_dir / "DejaVuSans.ttf",
        Path("assets/fonts/DejaVuSans.ttf").resolve(),
        Path("diagnoplan/assets/fonts/DejaVuSans.ttf").resolve(),
        Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"),
        Path("/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"),
        Path("/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf"),
        Path("/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"),
        Path("/usr/share/fonts/truetype/freefont/FreeSans.ttf"),
    ]
    bld_candidates = [
        base_dir / "assets" / "fonts" / "DejaVuSans-Bold.ttf",
        base_dir / "fonts" / "DejaVuSans-Bold.ttf",
        base_dir / "DejaVuSans-Bold.ttf",
        Path("assets/fonts/DejaVuSans-Bold.ttf").resolve(),
        Path("diagnoplan/assets/fonts/DejaVuSans-Bold.ttf").resolve(),
        Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"),
        Path("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"),
        Path("/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf"),
        Path("/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"),
        Path("/usr/share/fonts/truetype/freefont/FreeSansBold.ttf"),
    ]

    emb_reg = _materialize_embedded_font(_EMBEDDED_DEJAVU_REG_ZLIB_B64, "diagnoplan_dejavu_reg_v49.ttf")
    emb_bld = _materialize_embedded_font(_EMBEDDED_DEJAVU_BLD_ZLIB_B64, "diagnoplan_dejavu_bld_v49.ttf")
    if emb_reg:
        reg_candidates.append(emb_reg)
    if emb_bld:
        bld_candidates.append(emb_bld)

    registered = set(pdfmetrics.getRegisteredFontNames())
    font_reg = "Helvetica"
    font_bld = "Helvetica-Bold"

    for p in reg_candidates:
        if p.exists() and p.stat().st_size > 10000:
            try:
                if "DPFontReg" not in registered:
                    pdfmetrics.registerFont(TTFont("DPFontReg", str(p)))
                font_reg = "DPFontReg"
                break
            except Exception:
                continue

    for p in bld_candidates:
        if p.exists() and p.stat().st_size > 10000:
            try:
                if "DPFontBld" not in registered:
                    pdfmetrics.registerFont(TTFont("DPFontBld", str(p)))
                font_bld = "DPFontBld"
                break
            except Exception:
                continue

    if font_reg == "DPFontReg":
        if font_bld == "Helvetica-Bold":
            font_bld = "DPFontReg"
        try:
            registerFontFamily(
                "DPFontReg",
                normal="DPFontReg",
                bold=font_bld,
                italic="DPFontReg",
                boldItalic=font_bld,
            )
            registerFontFamily(
                font_bld,
                normal=font_bld,
                bold=font_bld,
                italic=font_bld,
                boldItalic=font_bld,
            )
        except Exception:
            pass

    return font_reg, font_bld


def build_poz_declaration_pdf() -> bytes:
    """Generuje klasyczny wzór deklaracji wyboru POZ (NFZ) w PDF (ReportLab) z polskimi znakami."""
    import io
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib.units import mm
    from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

    font_reg, font_bld = _ensure_polish_pdf_fonts()

    buf = io.BytesIO()
    doc = SimpleDocTemplate(
        buf,
        pagesize=A4,
        leftMargin=16 * mm,
        rightMargin=16 * mm,
        topMargin=15 * mm,
        bottomMargin=15 * mm,
        title="Wzór deklaracji wyboru POZ - DIAGNOPLAN",
    )

    title_style = ParagraphStyle(
        "TitlePOZ",
        fontName=font_bld,
        fontSize=14.5,
        leading=19,
        textColor=colors.HexColor("#0F2840"),
        spaceAfter=3,
    )
    sub_style = ParagraphStyle(
        "SubPOZ",
        fontName=font_reg,
        fontSize=9,
        leading=12,
        textColor=colors.HexColor("#475569"),
        spaceAfter=10,
    )
    sec_style = ParagraphStyle(
        "SecPOZ",
        fontName=font_bld,
        fontSize=10.5,
        leading=14,
        textColor=colors.HexColor("#0F766E"),
        spaceBefore=8,
        spaceAfter=4,
    )
    cell_lbl = ParagraphStyle(
        "LblPOZ",
        fontName=font_bld,
        fontSize=8.5,
        leading=11.5,
        textColor=colors.HexColor("#334155"),
    )
    cell_val = ParagraphStyle(
        "ValPOZ",
        fontName=font_reg,
        fontSize=9,
        leading=13,
        textColor=colors.HexColor("#0F172A"),
    )
    note_style = ParagraphStyle(
        "NotePOZ",
        fontName=font_reg,
        fontSize=8,
        leading=11.5,
        textColor=colors.HexColor("#475569"),
    )

    story = [
        Paragraph("WZÓR DEKLARACJI WYBORU POZ (PODSTAWOWA OPIEKA ZDROWOTNA)", title_style),
        Paragraph(
            "Dokument pomocniczy do wypełnienia i złożenia w wybranej placówce POZ (NFZ) — DIAGNOPLAN",
            sub_style,
        ),
        Paragraph("1. Rodzaj deklaracji (zaznacz X)", sec_style),
    ]

    kind_data = [
        [
            Paragraph("[  ]  Lekarz POZ", cell_val),
            Paragraph("[  ]  Pielęgniarka POZ", cell_val),
            Paragraph("[  ]  Położna POZ", cell_val),
        ],
        [
            Paragraph("[  ]  Wybór pierwszy", cell_val),
            Paragraph("[  ]  Zmiana wyboru", cell_val),
            Paragraph("Data: ____.____.202__ r.", cell_val),
        ],
    ]
    kind_tbl = Table(kind_data, colWidths=[60 * mm, 60 * mm, 58 * mm])
    kind_tbl.setStyle(
        TableStyle(
            [
                ("GRID", (0, 0), (-1, -1), 0.6, colors.HexColor("#CBD5E1")),
                ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#F8FAFC")),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
                ("LEFTPADDING", (0, 0), (-1, -1), 8),
            ]
        )
    )
    story.append(kind_tbl)

    story.append(Paragraph("2. Dane świadczeniobiorcy (pacjenta)", sec_style))
    patient_data = [
        [Paragraph("Nazwisko i imię (imiona)", cell_lbl), Paragraph("", cell_val)],
        [Paragraph("Numer PESEL (lub data urodzenia i seria/nr dokumentu)", cell_lbl), Paragraph("", cell_val)],
        [Paragraph("Adres zamieszkania (ulica, nr domu/lokalu, kod, miejscowość)", cell_lbl), Paragraph("", cell_val)],
        [Paragraph("Telefon kontaktowy / e-mail (opcjonalnie)", cell_lbl), Paragraph("", cell_val)],
        [Paragraph("Przedstawiciel ustawowy / opiekun (jeśli dotyczy)", cell_lbl), Paragraph("", cell_val)],
    ]
    pt_tbl = Table(patient_data, colWidths=[68 * mm, 110 * mm])
    pt_tbl.setStyle(
        TableStyle(
            [
                ("GRID", (0, 0), (-1, -1), 0.6, colors.HexColor("#CBD5E1")),
                ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#F1F5F9")),
                ("TOPPADDING", (0, 0), (-1, -1), 8),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
                ("LEFTPADDING", (0, 0), (-1, -1), 8),
            ]
        )
    )
    story.append(pt_tbl)

    story.append(Paragraph("3. Wybór świadczeniodawcy i osoby udzielającej świadczeń", sec_style))
    provider_data = [
        [Paragraph("Nazwa placówki POZ", cell_lbl), Paragraph("np. Radomskie Centrum Rodziny / Centrum Medyczne POLMED", cell_val)],
        [Paragraph("Adres placówki POZ", cell_lbl), Paragraph("", cell_val)],
        [Paragraph("Imię i nazwisko lekarza / pielęgniarki / położnej POZ", cell_lbl), Paragraph("", cell_val)],
    ]
    pr_tbl = Table(provider_data, colWidths=[68 * mm, 110 * mm])
    pr_tbl.setStyle(
        TableStyle(
            [
                ("GRID", (0, 0), (-1, -1), 0.6, colors.HexColor("#CBD5E1")),
                ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#F1F5F9")),
                ("TOPPADDING", (0, 0), (-1, -1), 8),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
                ("LEFTPADDING", (0, 0), (-1, -1), 8),
            ]
        )
    )
    story.append(pr_tbl)

    story.append(Spacer(1, 6))
    story.append(
        Paragraph(
            "Oświadczam, że powyższe dane są zgodne ze stanem faktycznym oraz że zapoznałem(-am) się z informacją "
            "o przetwarzaniu danych osobowych (RODO) udostępnioną przez świadczeniodawcę.",
            note_style,
        )
    )
    story.append(Spacer(1, 14))

    sig_data = [
        [
            Paragraph(".................................................................", cell_val),
            Paragraph(".................................................................", cell_val),
        ],
        [
            Paragraph("Miejscowość i data", cell_lbl),
            Paragraph("Czytelny podpis pacjenta lub opiekuna", cell_lbl),
        ],
    ]
    sig_tbl = Table(sig_data, colWidths=[89 * mm, 89 * mm])
    sig_tbl.setStyle(
        TableStyle(
            [
                ("ALIGN", (0, 0), (-1, 0), "CENTER"),
                ("ALIGN", (0, 1), (-1, 1), "CENTER"),
                ("TOPPADDING", (0, 0), (-1, -1), 2),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
            ]
        )
    )
    story.append(sig_tbl)

    story.append(Spacer(1, 10))
    story.append(
        Paragraph(
            "Wskazówka: deklarację POZ w ramach NFZ możesz też złożyć elektronicznie przez Internetowe Konto Pacjenta (IKP / pacjent.gov.pl). "
            "Wzór ma charakter pomocniczy; ostateczny formularz przyjmuje rejestracja wybranej placówki.",
            note_style,
        )
    )

    doc.build(story)
    return buf.getvalue()


def build_exam_prep_pdf(entry: dict) -> bytes:
    """Generuje klasyczny plan przygotowania i checklistę w PDF (ReportLab) z polskimi znakami."""
    import io
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib.units import mm
    from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

    font_reg, font_bld = _ensure_polish_pdf_fonts()

    buf = io.BytesIO()
    doc = SimpleDocTemplate(
        buf,
        pagesize=A4,
        leftMargin=15 * mm,
        rightMargin=15 * mm,
        topMargin=14 * mm,
        bottomMargin=14 * mm,
        title=f"Przygotowanie do badania - {entry.get('exam_short', 'DIAGNOPLAN')}",
    )

    title_st = ParagraphStyle(
        "PrepT",
        fontName=font_bld,
        fontSize=14.5,
        leading=18,
        textColor=colors.HexColor("#0F2840"),
        spaceAfter=2,
    )
    sub_st = ParagraphStyle(
        "PrepS",
        fontName=font_reg,
        fontSize=9,
        leading=12,
        textColor=colors.HexColor("#475569"),
        spaceAfter=8,
    )
    sec_st = ParagraphStyle(
        "PrepH",
        fontName=font_bld,
        fontSize=10.5,
        leading=14,
        textColor=colors.HexColor("#0F766E"),
        spaceBefore=8,
        spaceAfter=4,
    )
    body_st = ParagraphStyle(
        "PrepB",
        fontName=font_reg,
        fontSize=9,
        leading=12.5,
        textColor=colors.HexColor("#0F172A"),
    )
    note_st = ParagraphStyle(
        "PrepN",
        fontName=font_reg,
        fontSize=8,
        leading=11.5,
        textColor=colors.HexColor("#475569"),
    )

    exam_key = entry.get("exam_key", "")
    variant_name = entry.get("variant", "")
    ex_info = EXAMS.get(exam_key, {}).get("variants", {}).get(variant_name, {})

    exam_date_str = entry.get("date", "")
    try:
        exam_dt = datetime.strptime(exam_date_str, "%Y-%m-%d").date()
    except ValueError:
        exam_dt = None

    def _fmt_offset(days_before: int) -> str:
        if not exam_dt:
            return f"D-{days_before}"
        target_d = exam_dt - timedelta(days=days_before)
        if days_before == 0:
            return f"W dniu badania ({target_d.strftime('%d.%m.%Y')})"
        if days_before == 1:
            return f"Dzień przed ({target_d.strftime('%d.%m.%Y')})"
        return f"{days_before} dni przed ({target_d.strftime('%d.%m.%Y')})"

    meta_rows = [
        [
            Paragraph("<b>Badanie / wizyta:</b>", body_st),
            Paragraph(f"{entry.get('exam_name', entry.get('exam_short', ''))} — {variant_name}", body_st),
        ],
        [
            Paragraph("<b>Termin:</b>", body_st),
            Paragraph(
                f"{exam_date_str} o godz. {entry.get('time', '')}  |  Przypomnienie: {entry.get('reminder_time', '')}",
                body_st,
            ),
        ],
    ]
    if entry.get("visit_mode"):
        meta_rows.append([Paragraph("<b>Tryb:</b>", body_st), Paragraph(str(entry["visit_mode"]), body_st)])
    if entry.get("clinic"):
        meta_rows.append([Paragraph("<b>Pracownia / POZ:</b>", body_st), Paragraph(entry["clinic"], body_st)])
    if entry.get("notes"):
        meta_rows.append([Paragraph("<b>Notatka:</b>", body_st), Paragraph(entry["notes"], body_st)])

    story = [
        Paragraph("PLAN PRZYGOTOWANIA DO BADANIA — DO DRUKU", title_st),
        Paragraph(
            "DIAGNOPLAN — prywatna notatka i checklista (nie zastępuje zapisu w rejestracji ani porady lekarza)",
            sub_st,
        ),
    ]
    meta_tbl = Table(meta_rows, colWidths=[45 * mm, 135 * mm])
    meta_tbl.setStyle(
        TableStyle(
            [
                ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
                ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#F1F5F9")),
                ("TOPPADDING", (0, 0), (-1, -1), 5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
                ("LEFTPADDING", (0, 0), (-1, -1), 7),
            ]
        )
    )
    story.append(meta_tbl)

    milestones = ex_info.get("milestones", {})
    if milestones:
        story.append(Paragraph("Harmonogram — kiedy co zrobić", sec_st))
        sched_rows = [[Paragraph("<b>Kiedy</b>", body_st), Paragraph("<b>Co zrobić</b>", body_st)]]
        for offset in sorted(milestones.keys(), reverse=True):
            sched_rows.append(
                [Paragraph(f"<b>{_fmt_offset(int(offset))}</b>", body_st), Paragraph(str(milestones[offset]), body_st)]
            )
        sched_tbl = Table(sched_rows, colWidths=[52 * mm, 128 * mm])
        sched_tbl.setStyle(
            TableStyle(
                [
                    ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
                    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#E6F4F1")),
                    ("TOPPADDING", (0, 0), (-1, -1), 5),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
                    ("LEFTPADDING", (0, 0), (-1, -1), 7),
                ]
            )
        )
        story.append(sched_tbl)

    checklist = entry.get("checklist", [])
    if checklist:
        story.append(Paragraph("Checklista do odhaczania", sec_st))
        chk_rows = [[Paragraph("<b>Stan</b>", body_st), Paragraph("<b>Zadanie</b>", body_st)]]
        for item in checklist:
            mark = "[X]" if item.get("done") else "[  ]"
            chk_rows.append([Paragraph(mark, body_st), Paragraph(str(item.get("text", "")), body_st)])
        chk_tbl = Table(chk_rows, colWidths=[18 * mm, 162 * mm])
        chk_tbl.setStyle(
            TableStyle(
                [
                    ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
                    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#F1F5F9")),
                    ("TOPPADDING", (0, 0), (-1, -1), 4.5),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 4.5),
                    ("LEFTPADDING", (0, 0), (-1, -1), 6),
                ]
            )
        )
        story.append(chk_tbl)

    story.append(Spacer(1, 8))
    story.append(
        Paragraph(
            "Ważne: o przyjmowaniu leków, ostatecznym przygotowaniu oraz interpretacji wyniku zawsze decyduje lekarz "
            "oraz zalecenia pracowni, w której umówiono wizytę.",
            note_st,
        )
    )

    doc.build(story)
    return buf.getvalue()


def _prepare_text_for_speech(text: str) -> str:
    """Czyści emoji/tagi HTML oraz rozwija polskie skróty medyczne do naturalnego odczytu przez syntezator mowy."""
    import re as _re

    if not text:
        return ""
    s = html.unescape(str(text))
    s = _re.sub(r"<[^>]+>", " ", s)
    # Usuń emoji i symbole graficzne
    s = _re.sub(
        r"[\U00010000-\U0010ffff\u2600-\u27bf\ufe0f\u200d\u2022\u25aa\u25ab]",
        " ",
        s,
    )
    # Zastąp myślniki/separatory pauzą
    s = s.replace("|", ", ").replace("•", ", ").replace("–", " - ").replace("—", ", ")
    # Słownik skrótów medycznych i organizacyjnych (kolejność od najdłuższych)
    abbr_map = [
        (r"\bPET-CT\b", "pozytonowa tomografia emisyjna z tomografią komputerową"),
        (r"\bPET/CT\b", "pozytonowa tomografia emisyjna z tomografią komputerową"),
        (r"\bPET\b", "pozytonowa tomografia emisyjna"),
        (r"\bMR\b", "rezonans magnetyczny"),
        (r"\bMRI\b", "rezonans magnetyczny"),
        (r"\bTK\b", "tomografia komputerowa"),
        (r"\bCT\b", "tomografia komputerowa"),
        (r"\bRTG\b", "rentgen"),
        (r"\bUSG\b", "ultrasonografia"),
        (r"\bCESM\b", "mammografia spektralna z kontrastem"),
        (r"\bEEG\b", "elektroencefalografia"),
        (r"\bEMG\b", "elektromiografia"),
        (r"\bEKG\b", "elektrokardiogram"),
        (r"\beGFR\b", "szacunkowy wskaźnik przesączania kłębuszkowego"),
        (r"\bPOZ\b", "podstawowa opieka zdrowotna"),
        (r"\bNFZ\b", "Narodowy Fundusz Zdrowia"),
        (r"\bSOR\b", "Szpitalny Oddział Ratunkowy"),
        (r"\bNiŚOZ\b", "Nocna i Świąteczna Opieka Zdrowotna"),
        (r"\bIKP\b", "Internetowe Konto Pacjenta"),
        (r"\bPESEL\b", "numer pesel"),
        (r"\bRCO\b", "Radomskie Centrum Onkologii"),
        (r"\bL4\b", "zwolnienie lekarskie"),
        (r"\bCD\b", "płyta CD"),
        (r"\bnp\.", "na przykład"),
        (r"\btzw\.", "tak zwany"),
        (r"\bm\.in\.", "między innymi"),
        (r"\bok\.", "około"),
        (r"\bgodz\.", "godzina"),
        (r"\bmin\.", "minut"),
        (r"\btel\.", "telefon"),
        (r"\bul\.", "ulica"),
        (r"\bdr\b", "doktor"),
        (r"\bprof\.", "profesor"),
        (r"\bRODO\b", "ochrona danych osobowych RODO"),
        (r"\bPDF\b", "plik PDF"),
        (r"\bGPS\b", "nawigacja GPS"),
    ]
    for pattern, replacement in abbr_map:
        s = _re.sub(pattern, replacement, s, flags=_re.IGNORECASE if pattern in (r"\bnp\.", r"\btzw\.", r"\bm\.in\.", r"\bok\.", r"\bgodz\.", r"\bmin\.", r"\btel\.", r"\bul\.", r"\bdr\b", r"\bprof\.") else 0)
    # Popraw czytelność dat YYYY-MM-DD na DD.MM.YYYY
    s = _re.sub(r"\b(\d{4})-(\d{2})-(\d{2})\b", r"\3.\2.\1", s)
    # Zbierz wielokrotne spacje i znaki interpunkcyjne
    s = _re.sub(r"\s+", " ", s).strip()
    return s


def _build_entry_speech_text(entry: dict) -> str:
    """Buduje pełny tekst do odczytania głosowego dla zapisanego terminu badania lub wizyty POZ."""
    parts = [
        f"Zalecenia dla: {entry.get('exam_name', entry.get('exam_short', ''))}.",
    ]
    if entry.get("variant"):
        parts.append(f"Wariant: {entry['variant']}.")
    if entry.get("visit_mode"):
        parts.append(f"Tryb: {entry['visit_mode']}.")
    if entry.get("date"):
        t = entry.get("time", "")
        parts.append(f"Termin: {entry['date']}" + (f", godzina {t}." if t else "."))
    if entry.get("clinic"):
        parts.append(f"Placówka: {entry['clinic']}.")
    if entry.get("notes"):
        parts.append(f"Twoja notatka: {entry['notes']}.")

    checklist = entry.get("checklist", [])
    todo = [item["text"] for item in checklist if not item.get("done")]
    done = [item["text"] for item in checklist if item.get("done")]
    if todo:
        parts.append("Do zrobienia przed wizytą:")
        parts.extend(todo)
    elif done:
        parts.append("Wszystkie punkty z listy zostały już odhaczone.")
    return _prepare_text_for_speech(" ".join(parts))


def _build_variant_speech_text(ex_name: str, variant_name: str, v_data: dict) -> str:
    """Buduje tekst do odczytania głosowego dla wybranego wariantu przygotowania na karcie badania."""
    parts = [f"Przygotowanie do badania: {ex_name}. Wariant: {variant_name}."]
    for section_label, key in (
        ("Wcześniejsze przygotowanie:", "earlier"),
        ("Dzień przed badaniem:", "day_before"),
        ("W dniu badania:", "exam_day"),
        ("Co zabrać ze sobą:", "bring"),
    ):
        items = v_data.get(key) or []
        if items:
            parts.append(section_label)
            parts.extend(items)
    return _prepare_text_for_speech(" ".join(parts))


def _build_kb_speech_text(ex_name: str, kb: dict, simple_summary: str = "") -> str:
    """Buduje tekst do odczytania głosowego dla wybranego badania z Bazy wiedzy (streszczenie + pełny opis)."""
    parts = [f"Baza wiedzy o badaniu: {ex_name}."]
    if simple_summary:
        parts.append(f"W skrócie: {simple_summary}")
    if kb.get("referral_short"):
        parts.append(f"Skierowanie: {kb['referral_short']}.")
    if kb.get("what_is_it"):
        parts.append(f"Na czym polega badanie: {kb['what_is_it']}")
    if kb.get("why_done"):
        parts.append("Po co się je robi:")
        parts.extend(kb["why_done"])
    if kb.get("contraindications"):
        parts.append("Przeciwwskazania i środki ostrożności:")
        parts.extend(kb["contraindications"])
    if kb.get("glossary"):
        parts.append("Najczęstsze pojęcia w wyniku tego badania:")
        for term, desc in kb["glossary"]:
            parts.append(f"{term}: {desc}")
    return _prepare_text_for_speech(" ".join(parts))


def _build_comparisons_speech_text(items: list[dict], cat_title: str) -> str:
    """Buduje tekst do odczytania głosowego dla aktualnie wyświetlanej listy porównań radiologicznych."""
    if not items:
        return ""
    parts = [f"Baza porównań radiologicznych. Kategoria: {cat_title}. Liczba pozycji: {len(items)}."]
    for item in items:
        parts.append(
            f"{item['name']} ({item.get('modality', '')}). "
            f"Skojarzenie: {item.get('analogy', '')}. "
            f"Co oznacza w opisie: {item.get('meaning', '')}."
        )
    return _prepare_text_for_speech(" ".join(parts))


def _build_single_comparison_speech_text(item: dict) -> str:
    """Buduje tekst do odczytania głosowego dla jednego porównania radiologicznego."""
    parts = [
        f"Porównanie radiologiczne: {item.get('name', '')}.",
    ]
    if item.get("modality"):
        parts.append(f"Badanie: {item['modality']}.")
    if item.get("analogy"):
        parts.append(f"Skojarzenie: {item['analogy']}.")
    if item.get("meaning"):
        parts.append(f"Co oznacza w opisie: {item['meaning']}.")
    return _prepare_text_for_speech(" ".join(parts))


def render_inline_listen_icon(speech_text: str, tile_id: str) -> None:
    """Kompaktowa ikonka odsłuchu (Web Speech API, pl-PL) dla pojedynczego wpisu."""
    import streamlit.components.v1 as components

    safe_json = json.dumps(speech_text, ensure_ascii=False)
    safe_id = re.sub(r"[^a-zA-Z0-9_-]", "_", str(tile_id))
    widget_html = f"""<!DOCTYPE html>
<html lang="pl">
<head>
<meta charset="utf-8" />
<style>
  html, body {{
    margin: 0;
    padding: 0;
    background: transparent;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  }}
  .mini-tts {{
    display: inline-flex;
    align-items: center;
    gap: 5px;
  }}
  .mini-btn {{
    border: 1.5px solid #0F9085;
    background: #E6F4F1;
    color: #0F766E;
    border-radius: 999px;
    padding: 4px 10px;
    font-size: 12px;
    font-weight: 700;
    cursor: pointer;
    line-height: 1.2;
    white-space: nowrap;
  }}
  .mini-btn:hover {{
    background: #0F9085;
    color: #FFFFFF;
  }}
  .mini-stop {{
    border: 1px solid #CBD5E1;
    background: #FFFFFF;
    color: #334155;
    border-radius: 999px;
    padding: 4px 8px;
    font-size: 11.5px;
    font-weight: 700;
    cursor: pointer;
    line-height: 1.2;
  }}
  .mini-stop:hover {{
    background: #F1F5F9;
  }}
</style>
</head>
<body>
  <div class="mini-tts">
    <button id="play_{safe_id}" class="mini-btn" type="button" title="Odsłuchaj to porównanie">🔊 Odsłuchaj</button>
    <button id="stop_{safe_id}" class="mini-stop" type="button" title="Zatrzymaj odsłuch">⏹</button>
  </div>
<script>
(function() {{
  const textToRead = {safe_json};
  const playBtn = document.getElementById("play_{safe_id}");
  const stopBtn = document.getElementById("stop_{safe_id}");
  const femaleHints = [
    "zosia", "paulina", "ewa", "agnieszka", "kasia", "katarzyna",
    "maja", "anna", "aleksandra", "monika", "magda", "karolina",
    "female", "woman", "kobieta", "google polski"
  ];
  const maleHints = [
    "krzysztof", "marek", "jan", "adam", "piotr", "tomasz", "jacek",
    "michal", "michał", "male", "man", "mezczyzna", "mężczyzna"
  ];

  function pickPolishFemaleVoice() {{
    const voices = window.speechSynthesis ? window.speechSynthesis.getVoices() : [];
    const plVoices = voices.filter(v => v.lang && v.lang.toLowerCase().startsWith("pl"));
    if (!plVoices.length) return null;
    const explicitFemale = plVoices.find(v => {{
      const name = (v.name || "").toLowerCase();
      return femaleHints.some(h => name.includes(h));
    }});
    if (explicitFemale) return explicitFemale;
    const notMale = plVoices.find(v => {{
      const name = (v.name || "").toLowerCase();
      return !maleHints.some(h => name.includes(h));
    }});
    return notMale || plVoices[0];
  }}

  function speakNow() {{
    if (!("speechSynthesis" in window)) return;
    window.speechSynthesis.cancel();
    const utter = new SpeechSynthesisUtterance(textToRead);
    utter.lang = "pl-PL";
    utter.rate = 0.92;
    utter.pitch = 1.06;
    const plVoice = pickPolishFemaleVoice();
    if (plVoice) utter.voice = plVoice;
    window.speechSynthesis.speak(utter);
  }}

  if (window.speechSynthesis && window.speechSynthesis.onvoiceschanged !== undefined) {{
    window.speechSynthesis.onvoiceschanged = function() {{
      window.speechSynthesis.getVoices();
    }};
  }}

  playBtn.addEventListener("click", function() {{
    if (!("speechSynthesis" in window)) return;
    const voices = window.speechSynthesis.getVoices();
    if (voices && voices.length) speakNow();
    else setTimeout(speakNow, 150);
  }});

  stopBtn.addEventListener("click", function() {{
    if ("speechSynthesis" in window) window.speechSynthesis.cancel();
  }});
}})();
</script>
</body>
</html>
"""
    components.html(widget_html, height=34, scrolling=False)


SIMPLE_EXAM_SUMMARIES = {
    "TK": (
        "To bardzo dokładne badanie wykorzystujące promieniowanie rentgenowskie, które powstaje dzięki prądowi elektrycznemu w specjalnej lampie i przez ułamek sekundy przenika przez ciało. "
        "Aparat kręci się wokół Ciebie i robi serię zdjęć z różnych stron, a komputer składa je w plasterki — trochę jak krojenie bochenka chleba, żeby zajrzeć do środka bez rozcinania skórki. "
        "Samo promieniowanie nie jest obojętne dla organizmu, dlatego badanie wykonuje się wtedy, gdy jest naprawdę potrzebne i jego korzyść zdrowotna zdecydowanie przewyższa ryzyko. "
        "Dzisiejsze tomografy to nie sprzęt sprzed lat: same dopasowują i minimalizują dawkę do Twojej budowy ciała, dzięki czemu badanie jest szybkie i znacznie bezpieczniejsze."
    ),
    "MR": (
        "To badanie bez żadnego promieniowania rentgenowskiego — wykorzystuje silny magnes i fale radiowe, podobne w działaniu do tych znanych z codziennej elektroniki. "
        "Można je porównać do bardzo czułego aparatu fotograficznego reagującego na wodę w organizmie: ponieważ różne tkanki (np. mózg, mięśnie, ścięgna) mają różną zawartość wody, "
        "komputer zamienia ich sygnał na bardzo wyraźny obraz. W trakcie aparat głośno stuka — to zwykła praca cewek, a badanie jest bezpieczne dla osób bez przeciwwskazań takich jak wybrane implanty czy rozruszniki serca."
    ),
    "PET": (
        "To badanie pokazujące nie tylko kształt narządów, ale przede wszystkim to, jak intensywnie one pracują. "
        "Przed badaniem dostajesz bardzo małą dawkę specjalnego znacznika (najczęściej przypominającego cukier), który chętniej pobierają komórki o szybszej przemianie materii. "
        "Kamera wychwytuje ten ślad, jak na mapie cieplnej miasta widać najjaśniej oświetlone ulice, a jednocześnie aparat wykonuje tomografię komputerową (TK), żeby dokładnie wskazać miejsce. "
        "Promieniowanie w badaniu ma znaczenie i dlatego nie robi się go bez powodu, ale przynosi ogromną korzyść w dokładnym planowaniu leczenia — a nowoczesne skanery i czułe detektory pozwalają mocno ograniczyć dawkę znacznika i skrócić czas badania."
    ),
    "SCYNTYGRAFIA": (
        "To badanie pokazujące pracę konkretnego narządu (np. kości, tarczycy czy nerek) od środka. "
        "Najpierw podaje się malutką ilość radiofarmaceutyku, który sam wędruje do badanego miejsca, a potem specjalna kamera (gammakamera) robi zdjęcie tego, gdzie znacznik się zatrzymał. "
        "Przypomina to puszczenie kolorowego barwnika do rury, żeby sprawdzić, gdzie płynie swobodnie, a gdzie zwalnia. "
        "Choć wiąże się z niewielką dawką promieniowania, wykonuje się ją tylko dla wyraźnej korzyści diagnostycznej, a współczesne aparaty są dużo czulsze niż dawniej i pozwalają uzyskać czytelny obraz przy minimalnej dawce znacznika."
    ),
    "RTG": (
        "To klasyczne, szybkie prześwietlenie promieniami rentgenowskimi, które powstają w lampie zasilanej prądem elektrycznym i przez ułamek sekundy przenikają przez ciało. "
        "Promienie łatwo przechodzą przez powietrze i miękkie tkanki, ale zatrzymują się na gęstszych strukturach, jak kości — dlatego efekt jest jak cień dłoni przy świetle latarki. "
        "Promieniowanie jonizujące w dużych ilościach jest szkodliwe, ale w pojedynczym współczesnym zdjęciu RTG dawka jest bardzo mała (często porównywalna do naturalnego promieniowania z otoczenia w ciągu kilku dni). "
        "Nowoczesne aparaty cyfrowe automatycznie dobierają i ograniczają dawkę, a samo badanie daje lekarzowi bardzo szybką i ważną odpowiedź."
    ),
    "USG": (
        "To całkowicie bezbolesne badanie bez promieniowania, które wykorzystuje fale dźwiękowe o bardzo wysokiej częstotliwości, niesłyszalne dla człowieka. "
        "Głowica wysyła dźwięk do wnętrza ciała i słucha echa odbijającego się od narządów — dokładnie tak jak sonar na statku czy echolokacja u nietoperza. "
        "Komputer w ułamku sekundy zamienia to echo na ruchomy obraz na ekranie. To jedna z najbezpieczniejszych metod w medycynie, dlatego można ją wykonywać wielokrotnie, również u dzieci i kobiet w ciąży."
    ),
    "MAMMOGRAFIA": (
        "To specjalne zdjęcie rentgenowskie piersi — podobnie jak w RTG, promieniowanie powstaje tu dzięki prądowi elektrycznemu w lampie i przenika przez tkanki. "
        "Delikatne spłaszczenie piersi między dwiema płytkami jest jak rozprostowanie kartki papieru przed kserowaniem: dzięki temu tkanki się nie nakładają i lekarz może wypatrzeć nawet bardzo drobne zmiany, zanim będą wyczuwalne pod palcami. "
        "Warto wiedzieć, że dzisiejsza mammografia to zupełnie inna technologia niż 20 lat temu — dawniej stosowano znacznie większe dawki, a nowoczesne aparaty cyfrowe same je optymalizują i minimalizują, zachowując ogromną korzyść w postaci wczesnego wykrywania zmian."
    ),
    "MAMMOGRAFIA_CESM": (
        "To nowoczesna mammografia cyfrowa rozszerzona o podanie środka kontrastowego do żyły. "
        "Wykorzystuje minimalną dawkę promieniowania rentgenowskiego powstającego w lampie i robi dwa obrazy: klasyczny oraz pokazujący miejsca, do których napłynęło więcej krwi z kontrastem — trochę jak połączenie zdjęcia ulicy w dzień i w nocy, gdzie najlepiej oświetlone punkty od razu rzucają się w oczy. "
        "Jak każda współczesna metoda rentgenowska, aparat optymalizuje i minimalizuje dawkę, a badanie wykonuje się wtedy, gdy dokładniejsza ocena daje realną przewagę i korzyść zdrowotną."
    ),
    "BIOPSJA": (
        "To pobranie malutkiej próbki tkanki lub komórek cienką albo nieco grubszą igłą, żeby dokładnie obejrzeć ją pod mikroskopem. "
        "Aby igła trafiła precyzyjnie w wybrane miejsce, lekarz często patrzy na ekran USG, TK lub mammografii — to jak pobranie okruszka z konkretnego miejsca w cieście pod okiem kamery. "
        "Jeśli badanie wymaga wspomagania obrazowego (np. w TK lub mammografii), aparaty na bieżąco ograniczają dawkę promieniowania do minimum. Samo pobranie bywa nieco niekomfortowe, ale wynik od lekarza patomorfologa daje najpewniejszą odpowiedź i pozwala dobrze dobrać dalsze postępowanie."
    ),
    "KOLONOSKOPIA": (
        "To oglądanie jelita grubego od środka za pomocą cienkiej, elastycznej rurki z miniaturową kamerką i światełkiem — bez żadnego promieniowania. "
        "Przypomina to zaglądanie do rury kamerą inspekcyjną na żywo: lekarz od razu widzi ściany jelita na ekranie. "
        "Dzisiejsze endoskopy są cieńsze, bardziej giętkie i dają obraz w wysokiej rozdzielczości, a w razie potrzeby badanie można wykonać w znieczuleniu. Korzyść jest ogromna, bo pozwala nie tylko wykryć zmiany, ale często od razu usunąć drobne polipy."
    ),
    "GASTROSKOPIA": (
        "To badanie przełyku, żołądka i początku dwunastnicy od środka przy użyciu cienkiej, giętkiej kamery — bez promieniowania rentgenowskiego. "
        "Podobnie jak w kolonoskopii, wynik powstaje na żywo na ekranie monitora: lekarz ocenia stan śluzówki i w razie potrzeby od razu pobiera maleńką próbkę do badania pod mikroskopem. "
        "Współczesne aparaty są znacznie cieńsze i wygodniejsze niż dawniej, a badanie trwa zwykle tylko kilka minut i daje lekarzowi bardzo dokładne informacje."
    ),
    "BADANIA_KRWI": (
        "To sprawdzenie składu krwi pobranej z żyły w zgięciu łokcia lub z palca — bez żadnego promieniowania. "
        "Krew trafia do laboratorium, gdzie automatyczne analizatory liczą komórki (np. krwinki czerwone i białe) oraz mierzą stężenie różnych substancji — trochę jak badanie próbki wody, żeby sprawdzić, czy niczego w niej nie brakuje ani nie ma w nadmiarze. "
        "Dzisiejsze laboratoria używają bardzo dokładnych urządzeń wymagających znacznie mniejszych próbek niż kiedyś, a samo badanie jest szybkim i bezpiecznym źródłem wiedzy o ogólnym stanie organizmu."
    ),
    "MARKERY": (
        "To badanie próbki krwi pod kątem konkretnych białek i substancji wytwarzanych przez organizm w różnych sytuacjach (także przy stanach zapalnych lub chorobach nowotworowych) — bez promieniowania. "
        "Laboratorium mierzy ich ilość tak samo jak zwykłe badania krwi, za pomocą nowoczesnych, bardzo czułych analizatorów. "
        "Marker sam w sobie nie jest diagnozą — to raczej lampka kontrolna na desce rozdzielczej auta, która informuje lekarza, że warto dokładniej przyjrzeć się sytuacji i zestawić wynik z resztą badań."
    ),
    "GENETYCZNE": (
        "To odczytanie fragmentu naszej wewnętrznej instrukcji obsługi, czyli DNA, z próbki krwi lub śliny — całkowicie bez promieniowania. "
        "Laboratorium szuka w niej konkretnych zmian (mutacji) — trochę jak sprawdzanie książki pod kątem jednej zmienionej litery w ważnym zdaniu. "
        "Współczesne urządzenia potrafią odczytać te dane szybciej i dokładniej niż dawniej, a wynik pomaga lekarzowi ocenić ryzyko chorób lub dobrać najlepiej dopasowane leczenie."
    ),
    "EEG": (
        "To bezbolesne badanie bez promieniowania, które zapisuje naturalną aktywność elektryczną mózgu. "
        "Na głowie zakłada się czepek z małymi czujnikami, które same nic nie wysyłają — jedynie nasłuchują i rysują wykres fal na ekranie, podobnie jak mikrofon rejestrujący dźwięki albo sejsmograf zapisujący drgania ziemi. "
        "To w pełni bezpieczna metoda, którą można bez obaw powtarzać u dorosłych i dzieci."
    ),
    "EMG": (
        "To badanie sprawdzające, jak dobrze nerwy przewodzą sygnały do mięśni oraz jak same mięśnie reagują — bez promieniowania rentgenowskiego. "
        "Można je porównać do sprawdzania kabla elektrycznego w domu: czy prąd płynie sprawnie od gniazdka do żarówki i czy sama żarówka świeci tak, jak powinna. "
        "Wykorzystuje się tu delikatne, bezpieczne impulsy elektryczne, które mogą chwilowo lekko łaskotać lub szczypać, ale pomagają bardzo precyzyjnie ustalić przyczynę drętwienia czy osłabienia mięśni."
    ),
    "POZ": (
        "To wizyta u Twojego lekarza pierwszego kontaktu (rodzinnego, internisty lub pediatry) albo u pielęgniarki i położnej — bez żadnego obciążenia dla organizmu. "
        "Lekarz zbiera wywiad, bada Cię i na tej podstawie ustala plan działania — trochę jak koordynator, który od razu rozwiązuje prostsze sprawy (recepta, zwolnienie, szczepienie), a gdy potrzeba głębszej diagnostyki, dobiera odpowiednie, bezpieczne badania lub kieruje do specjalisty."
    ),
}

def _build_simple_summary_speech_text(ex_name: str, summary: str) -> str:
    """Buduje tekst do odsłuchu prostego streszczenia badania."""
    return _prepare_text_for_speech(f"W skrócie o badaniu: {ex_name}. {summary}")


def render_listen_tile(speech_text: str, tile_id: str, label: str = "🔊 ODSŁUCHAJ ZALECENIA") -> None:
    """Renderuje kafelek odsłuchu (Web Speech API, język pl-PL) z przyciskiem Stop — bez kosztów i kluczy API."""
    import streamlit.components.v1 as components

    safe_json = json.dumps(speech_text, ensure_ascii=False)
    safe_id = re.sub(r"[^a-zA-Z0-9_-]", "_", str(tile_id))
    safe_label = html.escape(label)
    widget_html = f"""<!DOCTYPE html>
<html lang="pl">
<head>
<meta charset="utf-8" />
<style>
  html, body {{
    margin: 0;
    padding: 0;
    background: transparent;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  }}
  .tts-row {{
    display: flex;
    gap: 8px;
    align-items: center;
    width: 100%;
    box-sizing: border-box;
    padding: 2px 0;
  }}
  .tts-btn {{
    flex: 1;
    border: 1.5px solid #0F9085;
    background: linear-gradient(135deg, #0F9085 0%, #0D7A71 100%);
    color: #FFFFFF;
    border-radius: 12px;
    padding: 10px 14px;
    font-size: 13.5px;
    font-weight: 800;
    cursor: pointer;
    letter-spacing: 0.2px;
    transition: opacity 0.15s ease;
  }}
  .tts-btn:hover {{ opacity: 0.92; }}
  .tts-stop {{
    border: 1.5px solid #CBD5E1;
    background: #FFFFFF;
    color: #0F2840;
    border-radius: 12px;
    padding: 10px 14px;
    font-size: 13px;
    font-weight: 700;
    cursor: pointer;
    white-space: nowrap;
  }}
  .tts-stop:hover {{ background: #F1F5F9; }}
  .tts-status {{
    font-size: 11.5px;
    color: #475569;
    margin-top: 3px;
    min-height: 15px;
  }}
</style>
</head>
<body>
  <div class="tts-row">
    <button id="play_{safe_id}" class="tts-btn" type="button">{safe_label}</button>
    <button id="stop_{safe_id}" class="tts-stop" type="button">⏹ Stop</button>
  </div>
  <div id="stat_{safe_id}" class="tts-status"></div>
<script>
(function() {{
  const textToRead = {safe_json};
  const playBtn = document.getElementById("play_{safe_id}");
  const stopBtn = document.getElementById("stop_{safe_id}");
  const statEl = document.getElementById("stat_{safe_id}");

  const femaleHints = [
    "zosia", "paulina", "ewa", "agnieszka", "kasia", "katarzyna",
    "maja", "anna", "aleksandra", "monika", "magda", "karolina",
    "female", "woman", "kobieta", "google polski"
  ];
  const maleHints = [
    "krzysztof", "marek", "jan", "adam", "piotr", "tomasz", "jacek",
    "michal", "michał", "male", "man", "mezczyzna", "mężczyzna"
  ];

  function pickPolishFemaleVoice() {{
    const voices = window.speechSynthesis ? window.speechSynthesis.getVoices() : [];
    const plVoices = voices.filter(
      v => v.lang && v.lang.toLowerCase().startsWith("pl")
    );
    if (!plVoices.length) return null;

    // 1. Szukaj wyraźnie kobiecego głosu po polsku
    const explicitFemale = plVoices.find(v => {{
      const name = (v.name || "").toLowerCase();
      return femaleHints.some(h => name.includes(h));
    }});
    if (explicitFemale) return explicitFemale;

    // 2. Wyklucz wyraźnie męskie głosy
    const notMale = plVoices.find(v => {{
      const name = (v.name || "").toLowerCase();
      return !maleHints.some(h => name.includes(h));
    }});
    if (notMale) return notMale;

    // 3. Dowolny dostępny polski głos
    return plVoices[0];
  }}

  function speakNow() {{
    if (!("speechSynthesis" in window)) {{
      statEl.textContent = "Ta przeglądarka nie obsługuje odczytu głosowego.";
      return;
    }}
    window.speechSynthesis.cancel();
    const utter = new SpeechSynthesisUtterance(textToRead);
    utter.lang = "pl-PL";
    utter.rate = 0.92;
    utter.pitch = 1.06;
    const plVoice = pickPolishFemaleVoice();
    if (plVoice) utter.voice = plVoice;
    utter.onstart = function() {{
      const vn = plVoice ? ` (${{plVoice.name}})` : "";
      statEl.textContent = `Odtwarzam zalecenia po polsku${{vn}}...`;
    }};
    utter.onend = function() {{ statEl.textContent = ""; }};
    utter.onerror = function() {{ statEl.textContent = "Nie udało się uruchomić lektora w tej przeglądarce."; }};
    window.speechSynthesis.speak(utter);
  }}

  if (window.speechSynthesis && window.speechSynthesis.onvoiceschanged !== undefined) {{
    window.speechSynthesis.onvoiceschanged = function() {{
      window.speechSynthesis.getVoices();
    }};
  }}

  playBtn.addEventListener("click", function() {{
    if (!("speechSynthesis" in window)) {{
      statEl.textContent = "Ta przeglądarka nie obsługuje odczytu głosowego.";
      return;
    }}
    const voices = window.speechSynthesis.getVoices();
    if (voices && voices.length) {{
      speakNow();
    }} else {{
      // Krótka pauza na asynchroniczne załadowanie głosów (iOS Safari / Chrome)
      setTimeout(speakNow, 150);
    }}
  }});

  stopBtn.addEventListener("click", function() {{
    if ("speechSynthesis" in window) {{
      window.speechSynthesis.cancel();
    }}
    statEl.textContent = "";
  }});
}})();
</script>
</body>
</html>
"""
    components.html(widget_html, height=64, scrolling=False)


def render_exam_details() -> None:
    ex_key = st.session_state.selected_exam
    ex = EXAMS[ex_key]
    icon_uri = get_exam_svg_data_uri(ex_key)

    c_back, c_kb = st.columns([1, 1])
    with c_back:
        if st.button("← Wróć do listy badań", use_container_width=True):
            st.session_state.page = "badania"
            st.rerun()
    with c_kb:
        if st.button("📚 Baza wiedzy o tym badaniu", use_container_width=True):
            st.session_state.kb_selected_exam = ex_key
            st.session_state.page = "wiedza_szczegoly"
            st.rerun()

    render_html(
        f"""
        <div class="exam-title-row">
            <img class="exam-title-icon" src="{icon_uri}" alt="{html.escape(ex['short'])}" />
            <div class="exam-title-text">{html.escape(ex['name'])}</div>
        </div>
        """
    )

    render_referral_box(ex_key)

    simple_summary = SIMPLE_EXAM_SUMMARIES.get(ex_key, "")
    if simple_summary:
        render_html(
            f"""
            <div class="oled-card" style="margin-top:8px;">
                <h4 style="margin-bottom:6px;">💡 W skrócie: czym jest to badanie i jak powstaje wynik?</h4>
                <p style="margin:0; line-height:1.52; color:var(--text-soft) !important;">{html.escape(simple_summary)}</p>
            </div>
            """
        )
        render_listen_tile(
            _build_simple_summary_speech_text(ex["name"], simple_summary),
            tile_id=f"sum_{ex_key}",
            label="🔊 ODSŁUCHAJ W SKRÓCIE",
        )

    if ex_key == "POZ":
        with st.container(border=True):
            st.markdown("**📄 Wzór deklaracji wyboru POZ (do pobrania)**")
            st.caption(
                "Pobierz gotowy wzór deklaracji w formacie PDF, aby wydrukować go lub wypełnić przed wizytą w placówce POZ."
            )
            st.download_button(
                label="⬇️ Pobierz wzór deklaracji POZ (PDF)",
                data=build_poz_declaration_pdf(),
                file_name="wzor_deklaracji_POZ.pdf",
                mime="application/pdf",
                use_container_width=True,
                key="download_poz_declaration_pdf",
            )

    variant_names = list(ex["variants"].keys())
    state_var_key = f"selected_variant_{ex_key}"
    if state_var_key not in st.session_state or st.session_state[state_var_key] not in variant_names:
        st.session_state[state_var_key] = variant_names[0]
    selected_variant = st.session_state[state_var_key]

    if len(variant_names) > 1:
        render_html('<div class="variant-section-label">Wybierz opcję badania (kliknij kafelek):</div>')
        grid_cls = "variant-grid-2" if len(variant_names) == 2 else "variant-grid-3"
        with st.container():
            render_html(f'<div class="variant-grid-marker {grid_cls}"></div>')
            for idx, v_name in enumerate(variant_names):
                v_data = ex["variants"][v_name]
                is_selected = v_name == selected_variant
                title_txt = v_data.get("card_title", v_name)
                desc_txt = v_data.get("card_desc", "")
                prefix = "✓ " if is_selected else ""
                btn_label = f"{prefix}**{title_txt}**\n\n{desc_txt}" if desc_txt else f"{prefix}**{title_txt}**"
                if st.button(
                    btn_label,
                    key=f"varbtn_{ex_key}_{idx}",
                    type="primary" if is_selected else "secondary",
                    use_container_width=True,
                ):
                    if not is_selected:
                        st.session_state[state_var_key] = v_name
                        st.rerun()
    else:
        v_data = ex["variants"][selected_variant]
        v_icon_uri = get_variant_svg_data_uri(v_data.get("icon_id", ""))
        v_title = v_data.get("card_title", selected_variant)
        v_desc = v_data.get("card_desc", "")
        render_html(
            f"""
            <div class="single-variant-card">
                <img class="single-variant-icon" src="{v_icon_uri}" alt="{html.escape(v_title)}" />
                <div>
                    <div class="single-variant-title">✓ {html.escape(v_title)}</div>
                    <div class="single-variant-desc">{html.escape(v_desc)}</div>
                </div>
            </div>
            """
        )

    info = ex["variants"][selected_variant]
    render_listen_tile(
        _build_variant_speech_text(ex["name"], selected_variant, info),
        tile_id=f"var_{ex_key}",
        label="🔊 ODSŁUCHAJ ZALECENIA",
    )

    def card_html(title: str, items: list[str]) -> str:
        lis = "".join(f"<li>{html.escape(txt)}</li>" for txt in items)
        return f'<div class="oled-card"><h4>{html.escape(title)}</h4><ul>{lis}</ul></div>'

    render_html(
        '<div class="prep-grid">'
        + card_html("📌 Co zrobić wcześniej", info["earlier"])
        + card_html("🌙 Dzień przed badaniem", info["day_before"])
        + card_html("☀️ W dniu badania", info["exam_day"])
        + card_html("🎒 Co zabrać ze sobą", info["bring"])
        + "</div>"
    )

    render_html(
        """
        <div class="disclaimer">
            <strong>Ważne:</strong> O modyfikacji lub odstawieniu leków zawsze decyduje lekarz.
            Zalecenia otrzymane bezpośrednio z Twojej pracowni mają pierwszeństwo przed ogólną instrukcją.
        </div>
        """
    )

    # Automatyczne wyszukiwanie najbliższych placówek wykonujących TO konkretne badanie
    st.markdown(f"#### 📍 Gdzie wykonać badanie {ex['short']}?")
    avail_for_exam = get_available_cities(ex_key)
    if avail_for_exam:
        render_html(
            f'<div class="facility-cities-hint">Placówki dobierane są automatycznie na podstawie Twojej lokalizacji. '
            f'<strong>Dostępne miejscowości w bazie dla {html.escape(ex["short"])}:</strong> '
            f'{html.escape(", ".join(avail_for_exam))}</div>'
        )
        with st.container():
            render_html('<div class="locate-row-marker"></div>')
            if st.session_state.get("manual_city_override"):
                if st.button("🎯 Wróć do automatycznej lokalizacji", key=f"exam_back_auto_btn_{ex_key}"):
                    _clear_manual_city_override(refresh_auto=(st.session_state.get("detected_location") is None))
                    st.rerun()
            else:
                if st.button("🔄 Odśwież lokalizację", key=f"exam_locate_btn_{ex_key}"):
                    _clear_manual_city_override(refresh_auto=True)
                    st.rerun()

        shown_geo_exam = _render_detected_location_suggestion(
            exam_key=ex_key,
            allow_pick_for_exam=ex_key,
            key_prefix=f"exam_{ex_key}",
        )

        all_for_exam = search_facilities(city_query="", exam_key=ex_key)
        if all_for_exam and (not shown_geo_exam or len(all_for_exam) > 1):
            with st.expander(
                f"📋 Pokaż wszystkie placówki dla {ex['short']} ({len(all_for_exam)})",
                expanded=False,
            ):
                for fac in all_for_exam:
                    _render_facility_card(fac, highlight_exam=ex_key)
                    if st.button(
                        f"➕ Wybierz „{fac['name']}” do formularza poniżej",
                        key=f"pick_all_{ex_key}_{fac['id']}",
                        use_container_width=True,
                    ):
                        st.session_state[f"prefill_clinic_{ex_key}"] = fac["name"]
                        st.rerun()
    else:
        render_html(
            f'<div class="facility-cities-hint">Dla badania <strong>{html.escape(ex["short"])}</strong> nie ma jeszcze przypisanej pracowni w bazie – '
            f'możesz sprawdzić aktualną ofertę w zakładce <strong>📍 Gdzie wykonać badanie</strong> lub wpisać swoją pracownię ręcznie poniżej.</div>'
        )

    st.markdown("#### 📅 Ustaw termin i codzienne przypomnienia")
    render_html(
        """
        <div class="disclaimer" style="margin-bottom:10px;">
            <strong>Uwaga — to tylko Twoja notatka i przypomnienie:</strong> wpisanie daty i godziny w aplikacji
            <strong>nie rezerwuje ani nie zapisuje wizyty</strong> w szpitalu lub pracowni. Termin musisz wcześniej
            umówić bezpośrednio w rejestracji placówki.
        </div>
        """
    )
    prefilled_clinic = st.session_state.get(f"prefill_clinic_{ex_key}", "")
    with st.form("add_exam_form"):
        col_d, col_t, col_r = st.columns(3)
        with col_d:
            exam_date = st.date_input("Data badania", value=date.today() + timedelta(days=7), min_value=date.today())
        with col_t:
            exam_time = st.time_input("Godzina badania", value=time(9, 0))
        with col_r:
            reminder_time = st.time_input("Godzina przypomnienia", value=time(8, 30))

        col_c, col_n = st.columns(2)
        with col_c:
            clinic = st.text_input(
                "Pracownia / szpital (opcjonalnie)",
                value=prefilled_clinic,
                placeholder="np. Radomskie Centrum Onkologii",
            )
        with col_n:
            if ex_key == "POZ":
                notes_label = "Zapisz sobie notatkę, o co chcesz zapytać swojego lekarza"
                notes_placeholder = "np. przedłużenie recepty, objawy, skierowanie na badania"
            else:
                notes_label = "Zapisz sobie notatkę, co chcesz zgłosić personelowi pracowni"
                notes_placeholder = "np. alergia na kontrast, klaustrofobia, leki, implanty"
            notes = st.text_input(notes_label, placeholder=notes_placeholder)

        visit_mode = st.radio(
            "Tryb wizyty / badania",
            options=["NFZ", "Komercyjnie"],
            horizontal=True,
            key=f"visit_mode_{ex_key}",
        )

        if st.form_submit_button("Zapisz termin i włącz przypomnienia", type="primary", use_container_width=True):
            checklist_items = info["earlier"] + info["day_before"] + info["bring"]
            new_entry = {
                "id": str(uuid.uuid4())[:8],
                "exam_key": ex_key,
                "exam_name": ex["name"],
                "exam_short": ex["short"],
                "icon": ex["icon"],
                "variant": selected_variant,
                "visit_mode": visit_mode,
                "date": exam_date.strftime("%Y-%m-%d"),
                "time": exam_time.strftime("%H:%M"),
                "reminder_time": reminder_time.strftime("%H:%M"),
                "clinic": clinic.strip(),
                "notes": notes.strip(),
                "checklist": [{"text": t, "done": False} for t in checklist_items],
            }
            conflict_report = analyze_exam_conflicts(new_entry, st.session_state.saved_exams)
            if conflict_report["has_warnings"]:
                st.session_state.pending_exam_entry = new_entry
                st.session_state.pending_conflict_report = conflict_report
                open_conflict_dialog()
            else:
                _commit_new_exam(new_entry)
                st.rerun()

    # Fallback inline (gdyby środowisko nie wspierało okien dialogowych)
    if _CONFLICT_DIALOG_DECORATOR is None and st.session_state.get("pending_exam_entry"):
        with st.container(border=True):
            _render_conflict_dialog_body()


def render_knowledge_base_home() -> None:
    st.markdown("#### 📚 Baza wiedzy o badaniach")
    st.caption(
        "Kliknij ikonę badania, aby dowiedzieć się, na czym polega, po co się je wykonuje, "
        "jakie są przeciwwskazania, czy potrzebujesz skierowania oraz jak rozumieć pojęcia z opisu."
    )

    render_doctor_notice()

    with st.container():
        render_html('<div class="exam-grid-marker"></div>')
        for key, item in EXAMS.items():
            if st.button(item["short"], key=f"kb_tile_{key}", use_container_width=True):
                st.session_state.kb_selected_exam = key
                st.session_state.page = "wiedza_szczegoly"
                st.rerun()

    render_html('<hr class="nav-divider">')

    with st.expander("📄 Czy potrzebuję skierowania? – szybkie zestawienie wszystkich badań"):
        rows_html = []
        for ex_key, ex in EXAMS.items():
            kb = KNOWLEDGE_BASE[ex_key]
            pill_cls = "ref-pill req" if kb["referral_level"] == "required" else "ref-pill"
            short_badge = kb["referral_short"].replace("Skierowanie: ", "")
            rows_html.append(
                f"<tr><td><strong>{html.escape(ex['short'])}</strong></td>"
                f"<td><span class='{pill_cls}'>{html.escape(short_badge)}</span></td></tr>"
            )
        render_html(
            f"""
            <table class="ref-table">
                <thead>
                    <tr><th>Badanie</th><th>Wymóg skierowania (NFZ / prywatnie)</th></tr>
                </thead>
                <tbody>{''.join(rows_html)}</tbody>
            </table>
            """
        )

    st.markdown("#### 🔍 Najczęstsze słówka radiologów i lekarzy w wynikach")
    st.caption("Wpisz słowo ze swojego opisu (np. BI-RADS, hipodensyjna, torbiel, SUVmax, osteofity), aby szybko zobaczyć jego ogólne znaczenie.")
    query = st.text_input(
        "Szukaj pojęcia w słowniczku",
        placeholder="np. torbiel, BI-RADS, hipoechogeniczna, restrykcja dyfuzji...",
        label_visibility="collapsed",
        key="glossary_search",
    ).strip().lower()

    filtered = [
        (term, desc)
        for term, desc in COMMON_RADIOLOGY_GLOSSARY
        if not query or query in term.lower() or query in desc.lower()
    ]

    if not filtered:
        render_html(
            '<div class="oled-card">Nie znaleziono tego pojęcia w ogólnym słowniczku. Sprawdź słowniczek wewnątrz konkretnego badania powyżej albo zapytaj lekarza prowadzącego.</div>'
        )
    else:
        items_html = "".join(
            f'<div class="glossary-item"><div class="glossary-term">{html.escape(term)}</div><div class="glossary-def">{html.escape(desc)}</div></div>'
            for term, desc in filtered
        )
        render_html(f'<div class="glossary-grid">{items_html}</div>')


def render_knowledge_base_detail() -> None:
    ex_key = st.session_state.kb_selected_exam
    ex = EXAMS[ex_key]
    kb = KNOWLEDGE_BASE[ex_key]
    icon_uri = get_exam_svg_data_uri(ex_key)

    c_back, c_prep = st.columns([1, 1])
    with c_back:
        if st.button("← Wróć do bazy wiedzy", use_container_width=True):
            st.session_state.page = "wiedza"
            st.rerun()
    with c_prep:
        if st.button("📋 Przygotowanie i termin →", type="primary", use_container_width=True):
            st.session_state.selected_exam = ex_key
            st.session_state.page = "szczegoly"
            st.rerun()

    render_html(
        f"""
        <div class="exam-title-row">
            <img class="exam-title-icon" src="{icon_uri}" alt="{html.escape(ex['short'])}" />
            <div class="exam-title-text">{html.escape(ex['name'])}</div>
        </div>
        """
    )

    render_referral_box(ex_key)

    simple_summary_kb = SIMPLE_EXAM_SUMMARIES.get(ex_key, "")
    summary_html = (
        f'<div style="margin-bottom:10px; padding-bottom:10px; border-bottom:1px solid var(--border);">'
        f'<div style="font-weight:700; color:var(--accent); margin-bottom:4px;">💡 W skrócie i jak powstaje wynik</div>'
        f'<p style="margin:0; line-height:1.52; color:var(--text-soft) !important;">{html.escape(simple_summary_kb)}</p>'
        f'</div>'
        if simple_summary_kb else ""
    )
    render_html(
        f"""
        <div class="oled-card" style="margin-top:8px;">
            <h4>🔬 Czym jest badanie i na czym polega?</h4>
            {summary_html}
            <p style="margin:0; line-height:1.52; color:var(--text-soft) !important;">{html.escape(kb['what_is_it'])}</p>
        </div>
        """
    )
    render_listen_tile(
        _build_kb_speech_text(ex["name"], kb, simple_summary=simple_summary_kb),
        tile_id=f"kb_{ex_key}",
        label="🔊 ODSŁUCHAJ OPIS BADANIA",
    )

    why_lis = "".join(f"<li>{html.escape(item)}</li>" for item in kb["why_done"])
    contra_lis = "".join(f"<li>{html.escape(item)}</li>" for item in kb["contraindications"])
    render_html(
        f"""
        <div class="prep-grid">
            <div class="oled-card">
                <h4>🎯 Po co się je robi?</h4>
                <ul>{why_lis}</ul>
            </div>
            <div class="oled-card">
                <h4>⚠️ Przeciwwskazania i środki ostrożności</h4>
                <ul>{contra_lis}</ul>
            </div>
        </div>
        """
    )

    st.markdown("#### 📖 Najczęstsze pojęcia w wyniku tego badania")
    gloss_html = "".join(
        f'<div class="glossary-item"><div class="glossary-term">{html.escape(term)}</div><div class="glossary-def">{html.escape(desc)}</div></div>'
        for term, desc in kb["glossary"]
    )
    render_html(f'<div class="glossary-grid">{gloss_html}</div>')

    render_doctor_notice()


def render_comparisons_base() -> None:
    st.markdown("#### 🦉 Baza porównań radiologicznych")
    st.caption(
        "Radiolodzy często porównują obrazy na zdjęciach do rzeczy codziennych, zwierząt, ptaków, "
        "natury czy jedzenia (np. mleczna szyba, dziób ptaka, plaster miodu, popcorn). "
        "Poniżej rozszyfrujesz najczęstsze z tych określeń."
    )

    render_doctor_notice()

    with st.container():
        render_html('<div class="comp-cat-marker"></div>')
        for cat_key, cat_data in COMPARISON_CATEGORIES.items():
            is_selected = st.session_state.comp_category == cat_key
            if cat_key == "all":
                cnt = len(RADIOLOGY_COMPARISONS)
            else:
                cnt = sum(1 for item in RADIOLOGY_COMPARISONS if item["category"] == cat_key)
            prefix = "✓ " if is_selected else ""
            label = f"{prefix}**{cat_data['title']} ({cnt})**\n\n{cat_data['desc']}"
            if st.button(
                label,
                key=f"compcat_{cat_key}",
                type="primary" if is_selected else "secondary",
                use_container_width=True,
            ):
                if not is_selected:
                    st.session_state.comp_category = cat_key
                    st.rerun()

    query = st.text_input(
        "Szukaj porównania",
        placeholder="Wpisz np. mlecznej szyby, sowa, ptaka, popcorn, motyl, drzewo, kolano...",
        label_visibility="collapsed",
        key="comp_search",
    ).strip().lower()

    active_cat = st.session_state.comp_category
    filtered = []
    for item in RADIOLOGY_COMPARISONS:
        if active_cat != "all" and item["category"] != active_cat:
            continue
        if query:
            haystack = f"{item['name']} {item['en']} {item['modality']} {item['analogy']} {item['meaning']}".lower()
            if query not in haystack:
                continue
        filtered.append(item)

    if not filtered:
        render_html(
            '<div class="oled-card">Nie znaleziono porównania dla wpisanej frazy. Wyczyść wyszukiwarkę lub wybierz kategorię <strong>Wszystkie</strong>.</div>'
        )
        return

    for idx, item in enumerate(filtered):
        card_html = (
            '<div class="comp-card">'
            '<div class="comp-head">'
            f'<div><div class="comp-title">{html.escape(item["name"])}</div>'
            f'<div class="comp-en">{html.escape(item["en"])}</div></div>'
            f'<span class="badge">{html.escape(item["modality"])}</span>'
            '</div>'
            f'<div class="comp-analogy"><strong>Skojarzenie:</strong> {html.escape(item["analogy"])}</div>'
            f'<div class="comp-meaning"><strong>Co oznacza w opisie:</strong> {html.escape(item["meaning"])}</div>'
            '</div>'
        )
        render_html(card_html)
        item_slug = re.sub(r"[^a-zA-Z0-9_-]", "_", str(item.get("name", idx)))[:28]
        render_inline_listen_icon(
            _build_single_comparison_speech_text(item),
            tile_id=f"comp_item_{idx}_{item_slug}",
        )
    render_doctor_notice()


def render_device_banner() -> None:
    dev = st.session_state.get("device_info", {})
    dev_icon = html.escape(dev.get("icon", "📱"))
    dev_label = html.escape(dev.get("label", "To urządzenie"))
    persistent = st.session_state.get("storage_persistent", True)

    if persistent:
        render_html(
            f"""
            <div class="device-pill">
                <div class="device-pill-icon">{dev_icon}</div>
                <div>
                    <strong>Pamięć prywatna tego urządzenia ({dev_label})</strong><br>
                    Zapisane wizyty przechowuje wyłącznie Twoja przeglądarka – inne osoby korzystające z aplikacji ich nie widzą.
                </div>
            </div>
            """
        )
    else:
        render_html(
            f"""
            <div class="device-pill warn">
                <div class="device-pill-icon">⚠️</div>
                <div>
                    <strong>Tryb prywatny przeglądarki ({dev_label})</strong><br>
                    Twoje wizyty są prywatne, ale w trybie Incognito mogą zniknąć po zamknięciu karty. Dla trwałego zapisu otwórz aplikację w zwykłej karcie przeglądarki.
                </div>
            </div>
            """
        )


def _perform_delete_exam(entry_id: str) -> None:
    target_idx = next(
        (i for i, item in enumerate(st.session_state.saved_exams) if item.get("id") == entry_id),
        None,
    )
    if target_idx is None:
        return
    entry = st.session_state.saved_exams.pop(target_idx)
    removed_label = f"{entry['exam_short']} ({entry['date']} godz. {entry['time']})"
    clinic_part = f" w placówce: {entry['clinic']}" if entry.get("clinic") else ""
    st.session_state.confirm_delete_id = None
    st.session_state.deleted_notice = (
        f"Usunięto z aplikacji badanie: {removed_label}. "
        f"Odwołaj wizytę w placówce{clinic_part} — nie blokuj innym terminu!"
    )
    mark_device_storage_dirty()


def _render_delete_warning_body(entry: dict) -> None:
    clinic_reminder = (
        f"<div class='cancel-alert-meta'>🏥 <strong>Placówka:</strong> {html.escape(entry['clinic'])}</div>"
        if entry.get("clinic")
        else ""
    )
    notes_reminder = (
        f"<div class='cancel-alert-meta'>📝 <strong>Notatki:</strong> {html.escape(entry['notes'])}</div>"
        if entry.get("notes")
        else ""
    )
    render_html(
        f"""
        <div class="cancel-alert-box">
            <div class="cancel-alert-title">📞 Odwołaj wizytę w placówce — nie blokuj innym terminu!</div>
            <div class="cancel-alert-highlight">
                Odwołaj wizytę w placówce — nie blokuj innym terminu. Na Twoje miejsce może pilnie czekać inny pacjent!
            </div>
            <div class="cancel-alert-body">
                Usunięcie badania <strong>{html.escape(entry['exam_short'])} ({html.escape(entry['date'])}, godz. {html.escape(entry['time'])})</strong>
                kasuje wyłącznie przypomnienie w aplikacji DIAGNOPLAN —
                <strong>nie odwołuje rezerwacji w szpitalu ani przychodni</strong>.
            </div>
            {clinic_reminder}
            {notes_reminder}
        </div>
        """
    )


_DIALOG_DECORATOR = getattr(st, "dialog", None) or getattr(st, "experimental_dialog", None)

if _DIALOG_DECORATOR is not None:

    @_DIALOG_DECORATOR("⚠️ Ważna informacja przed usunięciem badania")
    def open_delete_dialog(entry_id: str) -> None:
        entry = next(
            (item for item in st.session_state.saved_exams if item.get("id") == entry_id),
            None,
        )
        if entry is None:
            st.rerun()
            return

        _render_delete_warning_body(entry)

        with st.container():
            render_html('<div class="delete-confirm-marker"></div>')
            if st.button("↩️ Anuluj", key=f"dlg_del_no_{entry_id}", use_container_width=True):
                st.session_state.confirm_delete_id = None
                st.rerun()
            if st.button("🗑️ Tak, usuń badanie", key=f"confirm_del_yes_{entry_id}", use_container_width=True):
                _perform_delete_exam(entry_id)
                st.rerun()

else:

    def open_delete_dialog(entry_id: str) -> None:
        st.session_state.confirm_delete_id = entry_id
        st.rerun()


def render_my_exams() -> None:
    st.markdown("#### Moje zaplanowane badania")
    render_device_banner()

    if st.session_state.get("deleted_notice"):
        notice_txt = html.escape(st.session_state.deleted_notice)
        render_html(
            f"""
            <div class="deleted-toast-box">
                <strong>📞 Odwołaj wizytę w placówce — nie blokuj innym terminu!</strong><br>
                {notice_txt}
            </div>
            """
        )
        if st.button("OK, pamiętam o odwołaniu w placówce", key="dismiss_deleted_notice", use_container_width=True):
            st.session_state.deleted_notice = None
            st.rerun()

    if not st.session_state.saved_exams:
        render_html(
            '<div class="oled-card">Brak zapisanych badań na tym urządzeniu. Przejdź do zakładki <strong>Badania</strong> i dodaj swój termin.</div>'
        )
        return

    ordered_exams = sort_exams_by_date(st.session_state.saved_exams)
    has_upcoming = any(days_until(e["date"]) >= 0 for e in ordered_exams)
    past_header_shown = False

    for entry in ordered_exams:
        d_left = days_until(entry["date"])
        if d_left < 0 and has_upcoming and not past_header_shown:
            past_header_shown = True
            render_html('<hr class="nav-divider">')
            st.markdown("##### Zakończone badania")
        if d_left < 0:
            badge_html = '<span class="badge badge-done">Zakończone</span>'
        elif d_left == 0:
            badge_html = '<span class="badge badge-urgent">DZISIAJ!</span>'
        elif d_left == 1:
            badge_html = '<span class="badge badge-urgent">Jutro!</span>'
        elif d_left == 2:
            badge_html = '<span class="badge badge-urgent">Za 2 dni</span>'
        else:
            badge_html = f'<span class="badge">Za {d_left} dni</span>'

        checklist = entry.get("checklist", [])
        done_cnt = sum(1 for c in checklist if c.get("done"))
        total_cnt = len(checklist)
        clinic_html = f"<div class='card-clinic'>🏥 {html.escape(entry['clinic'])}</div>" if entry.get("clinic") else ""
        notes_html = f"<div class='card-notes'>📝 {html.escape(entry['notes'])}</div>" if entry.get("notes") else ""
        icon_uri = get_exam_svg_data_uri(entry.get("exam_key", ""))
        kb = KNOWLEDGE_BASE.get(entry.get("exam_key", ""), {})
        ref_txt = kb.get("referral_short", "")
        ref_html = f"<div class='card-notes'>📄 {html.escape(ref_txt)}</div>" if ref_txt else ""

        card_conflict = analyze_exam_conflicts(entry, st.session_state.saved_exams, exclude_id=entry["id"])
        conflict_note_html = ""
        if d_left >= 0 and card_conflict["has_warnings"]:
            real_issues = [w for w in card_conflict["warnings"] if w["category"] != "multi_day"]
            if real_issues:
                top_w = sorted(real_issues, key=lambda x: 0 if x["severity"] == "high" else 1)[0]
                c_cls = "card-conflict-note high" if top_w["severity"] == "high" else "card-conflict-note"
                ico = "🚨" if top_w["severity"] == "high" else "⚠️"
                conflict_note_html = f"<div class='{c_cls}'>{ico} <strong>Uwaga na kolizję:</strong> {html.escape(top_w['title'])}</div>"

        pct = int(round((done_cnt / total_cnt) * 100)) if total_cnt else 0
        render_html(
            f"""
            <div class="oled-card">
                <div style="display:flex; justify-content:space-between; align-items:center; gap:10px; flex-wrap:wrap;">
                    <div class="card-exam-head">
                        <img class="card-exam-icon" src="{icon_uri}" alt="{html.escape(entry['exam_short'])}" />
                        <strong>{html.escape(entry['exam_short'])} • {html.escape(entry['variant'])}</strong>
                    </div>
                    {badge_html}
                </div>
                {f"<div class='card-notes'>💳 Tryb: <strong>{html.escape(entry['visit_mode'])}</strong></div>" if entry.get("visit_mode") else ""}
                <div class="card-meta">
                    📅 {html.escape(entry['date'])} o godz. {html.escape(entry['time'])} &nbsp;|&nbsp; 🔔 Przypomnienie codziennie o {html.escape(entry['reminder_time'])}
                </div>
                {ref_html}
                {clinic_html}
                {notes_html}
                {conflict_note_html}
                <div class="card-progress">
                    Postęp przygotowania: {done_cnt}/{total_cnt} ({pct}%)
                </div>
                <div class="progress-track">
                    <div class="progress-fill" style="width:{pct}%;"></div>
                </div>
            </div>
            """
        )

        # Duży, wyrazisty czerwony kafelek "Dodaj do kalendarza" widoczny od razu pod kartą
        with st.container():
            render_html('<div class="calendar-cta-marker"></div>')
            st.download_button(
                label="📅 DODAJ DO KALENDARZA\n\nKliknij, aby zapisać badanie i codzienne przypomnienia (.ics)",
                data=build_ics_calendar(entry),
                file_name=safe_ics_filename(entry["exam_short"], entry["date"]),
                mime="text/calendar",
                use_container_width=True,
                key=f"ics_{entry['id']}",
            )

        # Checklista zawsze rozwinięta dla zaplanowanych badań (zakończone z przeszłości domyślnie zwinięte)
        with st.expander(
            f"✅ Checklista przygotowania ({entry['exam_short']} – {entry['date']})",
            expanded=(d_left >= 0),
        ):
            changed = False
            for c_idx, item in enumerate(checklist):
                val = st.checkbox(item["text"], value=item["done"], key=f"chk_{entry['id']}_{c_idx}")
                if val != item["done"]:
                    entry["checklist"][c_idx]["done"] = val
                    changed = True
            if changed:
                mark_device_storage_dirty()
                st.rerun()

            st.download_button(
                label="🖨️ Pobierz checklistę i harmonogram (PDF)",
                data=build_exam_prep_pdf(entry),
                file_name=f"przygotowanie_{entry['exam_short'].lower().replace(' ', '_')}_{entry['date']}.pdf",
                mime="application/pdf",
                use_container_width=True,
                key=f"pdf_prep_{entry['id']}",
            )

            render_listen_tile(
                _build_entry_speech_text(entry),
                tile_id=f"entry_{entry['id']}",
                label="🔊 ODSŁUCHAJ ZALECENIA",
            )

            col_edit, col_del = st.columns(2)
            with col_edit:
                is_editing = st.session_state.get("editing_exam_id") == entry["id"]
                if st.button(
                    "✏️ Zmień datę / termin",
                    key=f"edit_btn_{entry['id']}",
                    use_container_width=True,
                ):
                    st.session_state.editing_exam_id = None if is_editing else entry["id"]
                    st.rerun()
            with col_del:
                if st.button("🗑️ Usuń badanie", key=f"del_{entry['id']}", use_container_width=True):
                    open_delete_dialog(entry["id"])

            if st.session_state.get("editing_exam_id") == entry["id"]:
                try:
                    cur_d = datetime.strptime(entry["date"], "%Y-%m-%d").date()
                except ValueError:
                    cur_d = date.today() + timedelta(days=7)
                try:
                    cur_t = datetime.strptime(entry["time"], "%H:%M").time()
                except ValueError:
                    cur_t = time(9, 0)
                try:
                    cur_r = datetime.strptime(entry["reminder_time"], "%H:%M").time()
                except ValueError:
                    cur_r = time(8, 30)

                with st.form(f"edit_exam_form_{entry['id']}"):
                    st.caption("Zmień datę lub godzinę (nie musisz usuwać wpisu ani checklisty).")
                    ec1, ec2, ec3 = st.columns(3)
                    with ec1:
                        new_d = st.date_input("Nowa data", value=cur_d)
                    with ec2:
                        new_t = st.time_input("Nowa godzina", value=cur_t)
                    with ec3:
                        new_r = st.time_input("Przypomnienie", value=cur_r)
                    cur_mode = entry.get("visit_mode", "NFZ")
                    new_mode = st.radio(
                        "Tryb wizyty / badania",
                        options=["NFZ", "Komercyjnie"],
                        index=0 if cur_mode != "Komercyjnie" else 1,
                        horizontal=True,
                    )
                    new_clinic = st.text_input("Pracownia / POZ", value=entry.get("clinic", ""))
                    new_notes = st.text_input("Notatka", value=entry.get("notes", ""))

                    sc1, sc2 = st.columns(2)
                    with sc1:
                        save_edit = st.form_submit_button("💾 Zapisz nowy termin", type="primary", use_container_width=True)
                    with sc2:
                        cancel_edit = st.form_submit_button("Anuluj", use_container_width=True)

                    if save_edit:
                        entry["date"] = new_d.strftime("%Y-%m-%d")
                        entry["time"] = new_t.strftime("%H:%M")
                        entry["reminder_time"] = new_r.strftime("%H:%M")
                        entry["visit_mode"] = new_mode
                        entry["clinic"] = new_clinic.strip()
                        entry["notes"] = new_notes.strip()
                        st.session_state.saved_exams = sort_exams_by_date(st.session_state.saved_exams)
                        st.session_state.editing_exam_id = None
                        mark_device_storage_dirty()
                        st.rerun()
                    if cancel_edit:
                        st.session_state.editing_exam_id = None
                        st.rerun()

            # Fallback inline tuż pod przyciskiem (gdyby środowisko nie wspierało okien dialogowych)
            if _DIALOG_DECORATOR is None and st.session_state.confirm_delete_id == entry["id"]:
                _render_delete_warning_body(entry)
                with st.container():
                    render_html('<div class="delete-confirm-marker"></div>')
                    if st.button("↩️ Anuluj", key=f"confirm_del_no_{entry['id']}", use_container_width=True):
                        st.session_state.confirm_delete_id = None
                        st.rerun()
                    if st.button("🗑️ Tak, usuń badanie", key=f"confirm_del_yes_{entry['id']}", use_container_width=True):
                        _perform_delete_exam(entry["id"])
                        st.rerun()


def render_reminders_timeline(upcoming: list[dict]) -> None:
    st.markdown("#### Oś codziennych przypomnień")

    if not upcoming:
        render_html(
            '<div class="oled-card">Brak nadchodzących badań. Dodaj termin, a tutaj pojawi się codzienny plan powiadomień dzień po dniu.</div>'
        )
        return

    upcoming_ids = [e["id"] for e in upcoming]
    if st.session_state.get("selected_plan_exam_id") not in upcoming_ids:
        st.session_state.selected_plan_exam_id = upcoming_ids[0]
    active_id = st.session_state.selected_plan_exam_id

    if len(upcoming) == 1:
        section_lbl = "Twoje zaplanowane badanie (1):"
    else:
        section_lbl = f"Twoje zaplanowane badania ({len(upcoming)}) — kliknij ikonę, aby przełączyć:"
    render_html(f'<div class="variant-section-label">{section_lbl}</div>')

    grid_cls = f"plan-grid-{min(len(upcoming), 4)}"
    with st.container():
        render_html(f'<div class="plan-grid-marker {grid_cls}"></div>')
        for idx, item in enumerate(upcoming):
            is_selected = item["id"] == active_id
            dt_obj = datetime.strptime(item["date"], "%Y-%m-%d").date()
            date_pl = dt_obj.strftime("%d.%m.%Y")
            d_left_tile = days_until(item["date"])
            if d_left_tile == 0:
                when_short = "DZIŚ!"
            elif d_left_tile == 1:
                when_short = "Jutro!"
            else:
                when_short = f"za {d_left_tile} dni"
            prefix = "✓ " if is_selected else ""
            btn_label = f"{prefix}**{item['exam_short']}**\n\n📅 {date_pl} • {when_short}"
            safe_id = re.sub(r"[^a-zA-Z0-9_-]", "", str(item["id"]))
            if st.button(
                btn_label,
                key=f"plan_tile_{idx}_{safe_id}",
                type="primary" if is_selected else "secondary",
                use_container_width=True,
            ):
                if not is_selected:
                    st.session_state.selected_plan_exam_id = item["id"]
                    st.rerun()

    entry = next((e for e in upcoming if e["id"] == active_id), upcoming[0])
    target_date = datetime.strptime(entry["date"], "%Y-%m-%d").date()
    target_date_pl = target_date.strftime("%d.%m.%Y")
    icon_uri = get_exam_svg_data_uri(entry.get("exam_key", ""))
    clinic_part = f" &nbsp;|&nbsp; 🏥 {html.escape(entry['clinic'])}" if entry.get("clinic") else ""

    render_html(
        f"""
        <div class="plan-selected-bar">
            <img class="card-exam-icon" src="{icon_uri}" alt="{html.escape(entry['exam_short'])}" />
            <div>
                <div class="plan-selected-title">{html.escape(entry['exam_short'])} • {html.escape(entry['variant'])}</div>
                <div class="plan-selected-meta">
                    📅 {target_date_pl} o godz. {html.escape(entry['time'])} &nbsp;|&nbsp; 🔔 Przypomnienie codziennie o {html.escape(entry['reminder_time'])}{clinic_part}
                </div>
            </div>
        </div>
        """
    )

    cur = date.today()
    max_days = 14
    shown = 0

    while cur <= target_date and shown < max_days:
        d_left = (target_date - cur).days
        msg, is_critical = get_daily_message(entry["exam_key"], entry["variant"], d_left)
        day_label = "DZIŚ" if cur == date.today() else cur.strftime("%d.%m")
        if d_left == 0:
            left_label = "Dzień 0"
        elif d_left == 1:
            left_label = "-1 dzień"
        else:
            left_label = f"-{d_left} dni"
        row_cls = "timeline-row critical" if is_critical else "timeline-row"

        render_html(
            f"""
            <div class="{row_cls}">
                <div class="timeline-day">{day_label}<br><span>{left_label}</span></div>
                <div class="timeline-text">{html.escape(msg)}</div>
            </div>
            """
        )
        cur += timedelta(days=1)
        shown += 1

    if (target_date - date.today()).days >= max_days:
        st.caption("Wyświetlono najbliższe 14 dni. Pełny zestaw powiadomień pobierzesz plikiem .ics w zakładce Terminy.")


def _build_plan_fallback_css(plan_exams: list[dict] | None) -> str:
    if not plan_exams:
        return ""
    sel = (
        '[data-testid="stVerticalBlock"]:has(.plan-grid-marker)'
        ':not(:has([data-testid="stVerticalBlock"] .plan-grid-marker))'
    )
    icon_rules = []
    for idx, entry in enumerate(plan_exams):
        child_idx = idx + 2
        safe_id = re.sub(r"[^a-zA-Z0-9_-]", "", str(entry.get("id", "")))
        uri = get_exam_svg_data_uri(entry.get("exam_key", ""))
        icon_rules.append(
            f""".st-key-plan_tile_{idx}_{safe_id} button::before,
{sel} > div:nth-child({child_idx}) button::before {{
    background-image: url("{uri}");
}}"""
        )
    joined_icons = "\n".join(icon_rules)
    return f"""
<style>
    {sel} {{
        display: grid !important;
        grid-template-columns: repeat(4, minmax(0, 1fr)) !important;
        gap: 10px !important;
        align-items: stretch !important;
        margin: 4px 0 14px 0 !important;
    }}
    {sel}:has(.plan-grid-1) {{ grid-template-columns: minmax(0, 260px) !important; }}
    {sel}:has(.plan-grid-2) {{ grid-template-columns: repeat(2, minmax(0, 1fr)) !important; }}
    {sel}:has(.plan-grid-3) {{ grid-template-columns: repeat(3, minmax(0, 1fr)) !important; }}
    @media (max-width: 720px) {{
        {sel}, {sel}:has(.plan-grid-2), {sel}:has(.plan-grid-3) {{
            grid-template-columns: repeat(2, minmax(0, 1fr)) !important;
            gap: 8px !important;
        }}
        {sel}:has(.plan-grid-1) {{ grid-template-columns: 1fr !important; }}
    }}
    {sel} > div:has(.plan-grid-marker) {{ display: none !important; }}
    {sel} > div {{ width: 100% !important; min-width: 0 !important; margin: 0 !important; display: flex !important; }}
    {sel} [data-testid="stButton"] {{ width: 100% !important; display: flex !important; }}
    {sel} button {{
        width: 100% !important; height: 100% !important; min-height: 118px !important;
        display: flex !important; flex-direction: column !important; align-items: center !important;
        justify-content: flex-start !important; gap: 7px !important; padding: 12px 8px !important;
        border-radius: 18px !important; border: 2px solid var(--btn-border) !important; text-align: center !important;
    }}
    {sel} button::before {{
        content: "" !important; display: block !important; width: 46px !important; height: 46px !important;
        border-radius: 12px !important; background-size: contain !important; background-repeat: no-repeat !important;
        background-position: center !important; flex-shrink: 0 !important;
    }}
    {sel} button p {{ margin: 0 !important; line-height: 1.25 !important; text-align: center !important; }}
    {sel} button p:first-of-type {{ font-size: 14px !important; font-weight: 700 !important; }}
    {sel} button p:last-of-type:not(:first-of-type) {{ font-size: 12px !important; font-weight: 600 !important; margin-top: 4px !important; }}
    {sel} button[kind="primary"], {sel} button[data-testid="stBaseButton-primary"] {{
        background: var(--accent-grad) !important; border: 2px solid var(--accent) !important;
    }}
    {sel} button[kind="primary"] p, {sel} button[data-testid="stBaseButton-primary"] p {{ color: #FFFFFF !important; }}
    {joined_icons}
    .plan-selected-bar {{
        display: flex; align-items: center; gap: 12px; background: var(--card-bg);
        border: 1.5px solid var(--badge-border); border-radius: 16px; padding: 12px 15px; margin: 0 0 14px 0;
    }}
    .plan-selected-title {{ font-size: 14.5px; font-weight: 800; color: var(--text); }}
    .plan-selected-meta {{ font-size: 12.5px; color: var(--text-muted); margin-top: 3px; }}
</style>
"""


def _safe_get_css(
    theme_mode: str,
    active_exam: str | None,
    plan_exams: list[dict] | None,
) -> str:
    try:
        return _style_mod.get_css(theme_mode, active_exam, plan_exams)
    except TypeError:
        try:
            reloaded = importlib.reload(_style_mod)
            return reloaded.get_css(theme_mode, active_exam, plan_exams)
        except TypeError:
            base_css = _style_mod.get_css(theme_mode, active_exam)
            extra_css = _build_plan_fallback_css(plan_exams)
            return base_css + extra_css


def _render_about_modal_content() -> None:
    render_html(
        """
        <div class="about-card">
            <h4>🩺 Czym jest DIAGNOPLAN?</h4>
            <p>
                To bezpłatne narzędzie dla pacjentów, które pomaga spokojnie i dobrze przygotować się do badań diagnostycznych —
                od tomografii, rezonansu, PET-CT, mammografii i USG, po biopsje, endoskopię, badania krwi, EEG czy EMG.
                Zamiast szukać sprzecznych informacji w internecie, masz w jednym miejscu konkretny plan działania.
            </p>
        </div>
        <div class="about-card">
            <h4>✅ W czym pomaga aplikacja:</h4>
            <ul>
                <li><strong>Przygotowanie krok po kroku:</strong> wiesz, co załatwić kilka dni wcześniej, jak przygotować się dzień przed i co zabrać do pracowni, a każdy punkt możesz odhaczyć na checkliście.</li>
                <li><strong>Pilnowanie terminów i bezpieczeństwa:</strong> przypomnienia możesz wrzucić jednym kliknięciem do kalendarza w telefonie, a przy zapisywaniu kilku badań aplikacja ostrzeże przed kolizją (np. dwoma badaniami z kontrastem w krótkim odstępie).</li>
                <li><strong>Zrozumienie badania i wyniku:</strong> w Bazie wiedzy sprawdzisz, na czym polega badanie i czy potrzebujesz skierowania, a w Bazie porównań radiologicznych rozszyfrujesz określenia z opisów (jak <em>mleczna szyba</em> czy <em>plaster miodu</em>).</li>
            </ul>
        </div>
        <div class="about-privacy">
            <strong class="about-sec-head">🔒 Twoja prywatność:</strong>
            Aplikacja nie wymaga konta ani logowania. Zapisane terminy i notatki przechowywane są wyłącznie w pamięci Twojego telefonu lub komputera — nikt inny ich nie widzi.
        </div>
        <div class="about-note">
            <strong class="about-sec-head">👨‍⚕️ Ważna uwaga:</strong>
            Projekt powstał z wieloletniej praktyki w diagnostyce obrazowej (<em>by Łukasz Pruszyński</em>).
            Ma charakter organizacyjno-edukacyjny — nie zastępuje konsultacji medycznej.
            O przyjmowaniu leków, ostatecznym przygotowaniu i interpretacji wyniku zawsze decyduje lekarz oraz zalecenia Twojej pracowni.
        </div>
        """
    )


def _render_author_modal_content() -> None:
    render_html(
        """
        <div class="about-card">
            <h4>👨‍⚕️ Łukasz Pruszyński</h4>
            <p>
                <strong>Łukasz Pruszyński</strong> – elektroradiolog z 20-letnim stażem, zastępca kierownika
                Zakładu Diagnostyki Obrazowej i kierownik zespołu techników elektroradiologii w Radomskim Centrum Onkologii.
                Współtworzył tamtejszy zakład i jako jeden z pierwszych w Polsce wdrażał rozwiązania sztucznej inteligencji
                w codziennej diagnostyce obrazowej (rezonans magnetyczny, PET-CT, mammografia).
            </p>
        </div>
        <div class="about-card">
            <h4>🏆 Dorobek i rozwój</h4>
            <p>
                Zdobywca 1. miejsca w Polsce w plebiscycie Hipokrates 2025 (w 2026 roku zajął 2. miejsce),
                wyróżniony przez Naczelną Izbę Lekarską (NIL IN) za wdrożenia AI w opiece nad pacjentem
                oraz finalista czołowej trójki liderów zdrowia Medonet Awards 2026.
                Jest w trakcie studiów prawniczych ze specjalizacją z prawa medycznego.
            </p>
        </div>
        <div class="about-privacy" style="margin-bottom:4px;">
            <strong class="about-sec-head">💡 Skąd wziął się DIAGNOPLAN?</strong>
            DIAGNOPLAN stworzył na podstawie własnej praktyki w pracowni, żeby pacjenci nie musieli szukać
            przygotowań do badań po przypadkowych stronach w internecie.
        </div>
        """
    )


def _render_legal_modal_content() -> None:
    render_html(
        """
        <div class="about-card">
            <h4>© Prawa autorskie i własność intelektualna</h4>
            <p>
                <strong>© 2026–2027 Łukasz Pruszyński. Wszelkie prawa zastrzeżone.</strong><br>
                Aplikacja <strong>DIAGNOPLAN</strong>, jej nazwa, logotyp, identyfikacja wizualna, kod źródłowy,
                układ interfejsu, autorska koncepcja realizacyjna oraz wszystkie opracowania merytoryczne
                (instrukcje przygotowania, Baza wiedzy o badaniach, Baza porównań radiologicznych i system kontroli kolizji)
                stanowią własność intelektualną autora – <strong>Łukasza Pruszyńskiego</strong>.
            </p>
        </div>
        <div class="about-card">
            <h4>⚖️ Podstawa ochrony prawnej</h4>
            <ul>
                <li><strong>Ustawa z dnia 4 lutego 1994 r. o prawie autorskim i prawach pokrewnych</strong> – obejmuje ochroną aplikację jako program komputerowy (art. 74), strukturę i układ ekranów, teksty, opracowania oraz grafiki i ikony.</li>
                <li><strong>Ustawa z dnia 16 kwietnia 1993 r. o zwalczaniu nieuczciwej konkurencji</strong> – chroni nazwę <strong>DIAGNOPLAN</strong>, oznaczenie projektu oraz oryginalną koncepcję wdrożeniową przed bezprawnym kopiowaniem i naśladownictwem mogącym wprowadzać w błąd co do pochodzenia narzędzia.</li>
                <li><strong>Ustawa z dnia 23 kwietnia 1964 r. – Kodeks cywilny</strong> – w zakresie ochrony dóbr osobistych oraz prawa do autorstwa projektu.</li>
            </ul>
        </div>
        <div class="about-note" style="margin-bottom:4px;">
            <strong class="about-sec-head">🚫 Zakaz kopiowania i używania bez zgody</strong>
            Z aplikacji można korzystać bezpłatnie wyłącznie na własny użytek osobisty. Kopiowanie, powielanie,
            modyfikowanie, rozpowszechnianie w całości lub we fragmentach, wykorzystywanie komercyjne lub instytucjonalne
            oraz posługiwanie się nazwą i logo <strong>DIAGNOPLAN</strong> bez uprzedniej pisemnej zgody autora jest zabronione
            i może skutkować odpowiedzialnością cywilną oraz karną przewidzianą w obowiązujących przepisach prawa.
        </div>
        """
    )


_ABOUT_DIALOG_DECORATOR = getattr(st, "dialog", None) or getattr(st, "experimental_dialog", None)

if _ABOUT_DIALOG_DECORATOR is not None:

    @_ABOUT_DIALOG_DECORATOR("ℹ️ O aplikacji")
    def open_about_dialog() -> None:
        _render_about_modal_content()

    @_ABOUT_DIALOG_DECORATOR("👤 O autorze")
    def open_author_dialog() -> None:
        _render_author_modal_content()

    @_ABOUT_DIALOG_DECORATOR("⚖️ Prawa autorskie i zastrzeżenia")
    def open_legal_dialog() -> None:
        _render_legal_modal_content()

else:

    def open_about_dialog() -> None:
        st.session_state.show_author_inline = False
        st.session_state.show_legal_inline = False
        st.session_state.show_about_inline = not st.session_state.show_about_inline
        st.rerun()

    def open_author_dialog() -> None:
        st.session_state.show_about_inline = False
        st.session_state.show_legal_inline = False
        st.session_state.show_author_inline = not st.session_state.show_author_inline
        st.rerun()

    def open_legal_dialog() -> None:
        st.session_state.show_about_inline = False
        st.session_state.show_author_inline = False
        st.session_state.show_legal_inline = not st.session_state.show_legal_inline
        st.rerun()


def main() -> None:
    init_state()
    sync_device_storage(set(THEME_OPTIONS.keys()))

    upcoming = get_upcoming_exams(st.session_state.saved_exams)
    active_exam = st.session_state.selected_exam if st.session_state.page == "szczegoly" else None
    plan_exams = upcoming if st.session_state.page == "przypomnienia" else None
    st.markdown(_safe_get_css(st.session_state.theme_mode, active_exam, plan_exams), unsafe_allow_html=True)

    render_header(upcoming)

    if st.session_state.page == "badania":
        render_exams_grid()
    elif st.session_state.page == "szczegoly":
        render_exam_details()
    elif st.session_state.page == "wiedza":
        render_knowledge_base_home()
    elif st.session_state.page == "wiedza_szczegoly":
        render_knowledge_base_detail()
    elif st.session_state.page == "porownania":
        render_comparisons_base()
    elif st.session_state.page == "placowki":
        render_facilities_finder()
    elif st.session_state.page == "moje":
        render_my_exams()
    elif st.session_state.page == "przypomnienia":
        render_reminders_timeline(upcoming)

    render_html(
        '<div class="app-footer">DIAGNOPLAN by Pruszyński 2027 • Dane zapisywane wyłącznie w pamięci Twojego urządzenia • Za interpretację wyników zawsze odpowiada lekarz kierujący</div>'
    )

    with st.container():
        render_html('<div class="about-footer-marker"></div>')
        if st.button("ℹ️ O aplikacji", key="about_app_btn"):
            open_about_dialog()
        if st.button("👤 O autorze", key="about_author_btn"):
            open_author_dialog()
        if st.button("⚖️ Prawa autorskie", key="about_legal_btn"):
            open_legal_dialog()

    if _ABOUT_DIALOG_DECORATOR is None and st.session_state.get("show_about_inline"):
        with st.container(border=True):
            _render_about_modal_content()
            if st.button("Zamknij", key="close_about_inline", use_container_width=True):
                st.session_state.show_about_inline = False
                st.rerun()

    if _ABOUT_DIALOG_DECORATOR is None and st.session_state.get("show_author_inline"):
        with st.container(border=True):
            _render_author_modal_content()
            if st.button("Zamknij", key="close_author_inline", use_container_width=True):
                st.session_state.show_author_inline = False
                st.rerun()

    if _ABOUT_DIALOG_DECORATOR is None and st.session_state.get("show_legal_inline"):
        with st.container(border=True):
            _render_legal_modal_content()
            if st.button("Zamknij", key="close_legal_inline", use_container_width=True):
                st.session_state.show_legal_inline = False
                st.rerun()


if __name__ == "__main__":
    main()
