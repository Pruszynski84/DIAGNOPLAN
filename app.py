import base64
import html
import importlib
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
    if "exams_funding_filter" not in st.session_state:
        st.session_state.exams_funding_filter = "ALL"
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


NFZ_ELIGIBLE_EXAMS = {
    "TK",
    "MR",
    "PET",
    "SCYNTYGRAFIA",
    "RTG",
    "USG",
    "MAMMOGRAFIA",
    "BIOPSJA",
    "KOLONOSKOPIA",
    "GASTROSKOPIA",
    "BADANIA_KRWI",
    "EEG",
    "EMG",
    "POZ",
}
COMMERCIAL_FOCUS_EXAMS = {
    "MAMMOGRAFIA_CESM",
    "MARKERY",
    "GENETYCZNE",
    "MR",
    "TK",
    "USG",
    "BADANIA_KRWI",
}


def render_exams_grid() -> None:
    st.markdown("#### Wybierz zaplanowane badanie")

    funding = st.session_state.get("exams_funding_filter", "ALL")
    with st.container():
        render_html('<div class="funding-filter-marker"></div>')
        if st.button("Wszystkie", key="fund_all", type="primary" if funding == "ALL" else "secondary", use_container_width=True):
            st.session_state.exams_funding_filter = "ALL"
            st.rerun()
        if st.button("🏥 Badania NFZ", key="fund_nfz", type="primary" if funding == "NFZ" else "secondary", use_container_width=True):
            st.session_state.exams_funding_filter = "NFZ"
            st.rerun()
        if st.button("💳 Badania komercyjne", key="fund_comm", type="primary" if funding == "COMM" else "secondary", use_container_width=True):
            st.session_state.exams_funding_filter = "COMM"
            st.rerun()

    if funding == "NFZ":
        visible_keys = [k for k in EXAMS if k in NFZ_ELIGIBLE_EXAMS]
        render_html(
            '<div class="funding-note">Pokazujemy badania i świadczenia dostępne w ramach <strong>NFZ</strong> '
            '(wymagają skierowania lub aktywnej deklaracji POZ — z wyjątkiem programów przesiewowych spełniających kryteria).</div>'
        )
    elif funding == "COMM":
        visible_keys = [k for k in EXAMS if k in COMMERCIAL_FOCUS_EXAMS]
        render_html(
            '<div class="funding-note">Pokazujemy badania często wykonywane <strong>komercyjnie / prywatnie</strong> '
            '(np. wybrane panele genetyczne, markery, CESM oraz szybkie terminy badań obrazowych).</div>'
        )
    else:
        visible_keys = list(EXAMS.keys())

    with st.container():
        render_html('<div class="exam-grid-marker"></div>')
        for key in visible_keys:
            item = EXAMS[key]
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


def _register_polish_pdf_fonts() -> tuple[str, str]:
    """
    Rejestruje czcionkę TrueType obsługującą polskie znaki (ą, ć, ę, ł, ń, ó, ś, ź, ż)
    w ReportLab. Szuka najpierw czcionek dołączonych obok app.py (np. assets/fonts/),
    a następnie typowych ścieżek systemowych na Linuxie / Streamlit Cloud / macOS.
    """
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont

    base_dir = Path(__file__).resolve().parent
    reg_candidates = [
        base_dir / "assets" / "fonts" / "DejaVuSans.ttf",
        base_dir / "fonts" / "DejaVuSans.ttf",
        Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"),
        Path("/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"),
        Path("/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"),
        Path("/usr/share/fonts/truetype/freefont/FreeSans.ttf"),
        Path("/System/Library/Fonts/Supplemental/Arial Unicode.ttf"),
        Path("/Library/Fonts/Arial Unicode.ttf"),
    ]
    bld_candidates = [
        base_dir / "assets" / "fonts" / "DejaVuSans-Bold.ttf",
        base_dir / "fonts" / "DejaVuSans-Bold.ttf",
        Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"),
        Path("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"),
        Path("/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"),
        Path("/usr/share/fonts/truetype/freefont/FreeSansBold.ttf"),
        Path("/System/Library/Fonts/Supplemental/Arial Bold.ttf"),
    ]

    reg_name = "Helvetica"
    bld_name = "Helvetica-Bold"

    for p in reg_candidates:
        if p.exists():
            try:
                if "DPFontReg" not in pdfmetrics.getRegisteredFontNames():
                    pdfmetrics.registerFont(TTFont("DPFontReg", str(p)))
                reg_name = "DPFontReg"
                break
            except Exception:
                pass

    for p in bld_candidates:
        if p.exists():
            try:
                if "DPFontBld" not in pdfmetrics.getRegisteredFontNames():
                    pdfmetrics.registerFont(TTFont("DPFontBld", str(p)))
                bld_name = "DPFontBld"
                break
            except Exception:
                pass

    if reg_name == "DPFontReg" and bld_name == "Helvetica-Bold":
        bld_name = "DPFontReg"
    return reg_name, bld_name


def build_poz_declaration_pdf() -> bytes:
    """Generuje czytelny wzór deklaracji wyboru POZ (NFZ) w formacie PDF do pobrania i wypełnienia."""
    try:
        import io
        from reportlab.lib import colors
        from reportlab.lib.pagesizes import A4
        from reportlab.lib.styles import ParagraphStyle
        from reportlab.lib.units import mm
        from reportlab.pdfbase import pdfmetrics
        from reportlab.pdfbase.ttfonts import TTFont
        from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

        font_reg, font_bld = _register_polish_pdf_fonts()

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
            fontSize=15,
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
            leading=11,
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
            leading=11,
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
        kind_tbl.setStyle(TableStyle([
            ("GRID", (0, 0), (-1, -1), 0.6, colors.HexColor("#CBD5E1")),
            ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#F8FAFC")),
            ("TOPPADDING", (0, 0), (-1, -1), 6),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ]))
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
        pt_tbl.setStyle(TableStyle([
            ("GRID", (0, 0), (-1, -1), 0.6, colors.HexColor("#CBD5E1")),
            ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#F1F5F9")),
            ("TOPPADDING", (0, 0), (-1, -1), 8),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
            ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ]))
        story.append(pt_tbl)

        story.append(Paragraph("3. Wybór świadczeniodawcy i osoby udzielającej świadczeń", sec_style))
        provider_data = [
            [Paragraph("Nazwa placówki POZ", cell_lbl), Paragraph("np. Radomskie Centrum Rodziny / Centrum Medyczne POLMED", cell_val)],
            [Paragraph("Adres placówki POZ", cell_lbl), Paragraph("", cell_val)],
            [Paragraph("Imię i nazwisko lekarza / pielęgniarki / położnej POZ", cell_lbl), Paragraph("", cell_val)],
        ]
        pr_tbl = Table(provider_data, colWidths=[68 * mm, 110 * mm])
        pr_tbl.setStyle(TableStyle([
            ("GRID", (0, 0), (-1, -1), 0.6, colors.HexColor("#CBD5E1")),
            ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#F1F5F9")),
            ("TOPPADDING", (0, 0), (-1, -1), 8),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
            ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ]))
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
            [".................................................................", "................................................................."],
            [Paragraph("Miejscowość i data", cell_lbl), Paragraph("Czytelny podpis pacjenta lub opiekuna", cell_lbl)],
        ]
        sig_tbl = Table(sig_data, colWidths=[89 * mm, 89 * mm])
        sig_tbl.setStyle(TableStyle([
            ("ALIGN", (0, 0), (-1, 0), "CENTER"),
            ("ALIGN", (0, 1), (-1, 1), "CENTER"),
            ("TOPPADDING", (0, 0), (-1, -1), 2),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
        ]))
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
    except Exception:
        lines = [
            "WZOR DEKLARACJI WYBORU POZ (NFZ) - DIAGNOPLAN",
            "Rodzaj: [ ] Lekarz POZ   [ ] Pielegniarka POZ   [ ] Polozna POZ",
            "Imie i nazwisko: ________________________________________",
            "PESEL: __________________________________________________",
            "Adres: __________________________________________________",
            "Placowka POZ: ___________________________________________",
            "Lekarz / pielegniarka / polozna: ________________________",
            "Data i podpis: __________________________________________",
        ]
        esc = "\n".join(f"({ln}) Tj T*" for ln in lines)
        stream = f"BT /F1 11 Tf 45 780 Td 18 TL {esc} ET".encode("latin-1", errors="replace")
        objs = [
            b"1 0 obj << /Type /Catalog /Pages 2 0 R >> endobj\n",
            b"2 0 obj << /Type /Pages /Kids [3 0 R] /Count 1 >> endobj\n",
            b"3 0 obj << /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] /Contents 4 0 R /Resources << /Font << /F1 5 0 R >> >> >> endobj\n",
            f"4 0 obj << /Length {len(stream)} >> stream\n".encode("ascii") + stream + b"\nendstream endobj\n",
            b"5 0 obj << /Type /Font /Subtype /Type1 /BaseFont /Helvetica >> endobj\n",
        ]
        out = bytearray(b"%PDF-1.4\n")
        offsets = [0]
        for obj in objs:
            offsets.append(len(out))
            out.extend(obj)
        xref_pos = len(out)
        out.extend(f"xref\n0 {len(offsets)}\n0000000000 65535 f \n".encode("ascii"))
        for off in offsets[1:]:
            out.extend(f"{off:010d} 00000 n \n".encode("ascii"))
        out.extend(f"trailer << /Size {len(offsets)} /Root 1 0 R >>\nstartxref\n{xref_pos}\n%%EOF\n".encode("ascii"))
        return bytes(out)


def build_exam_prep_pdf(entry: dict) -> bytes:
    """Generuje czytelny PDF z checklistą i harmonogramem przygotowań do wydrukowania (np. dla bliskich)."""
    try:
        import io
        from reportlab.lib import colors
        from reportlab.lib.pagesizes import A4
        from reportlab.lib.styles import ParagraphStyle
        from reportlab.lib.units import mm
        from reportlab.pdfbase import pdfmetrics
        from reportlab.pdfbase.ttfonts import TTFont
        from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

        font_reg, font_bld = _register_polish_pdf_fonts()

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

        title_st = ParagraphStyle("PrepT", fontName=font_bld, fontSize=14.5, leading=18, textColor=colors.HexColor("#0F2840"), spaceAfter=2)
        sub_st = ParagraphStyle("PrepS", fontName=font_reg, fontSize=9, leading=12, textColor=colors.HexColor("#475569"), spaceAfter=8)
        sec_st = ParagraphStyle("PrepH", fontName=font_bld, fontSize=10.5, leading=14, textColor=colors.HexColor("#0F766E"), spaceBefore=8, spaceAfter=4)
        body_st = ParagraphStyle("PrepB", fontName=font_reg, fontSize=9, leading=12.5, textColor=colors.HexColor("#0F172A"))
        note_st = ParagraphStyle("PrepN", fontName=font_reg, fontSize=8, leading=11, textColor=colors.HexColor("#475569"))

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
            [Paragraph("<b>Badanie / wizyta:</b>", body_st), Paragraph(f"{entry.get('exam_name', entry.get('exam_short', ''))} — {variant_name}", body_st)],
            [Paragraph("<b>Termin:</b>", body_st), Paragraph(f"{exam_date_str} o godz. {entry.get('time', '')}  |  Przypomnienie: {entry.get('reminder_time', '')}", body_st)],
        ]
        if entry.get("clinic"):
            meta_rows.append([Paragraph("<b>Pracownia / POZ:</b>", body_st), Paragraph(entry["clinic"], body_st)])
        if entry.get("notes"):
            meta_rows.append([Paragraph("<b>Notatka:</b>", body_st), Paragraph(entry["notes"], body_st)])

        story = [
            Paragraph("PLAN PRZYGOTOWANIA DO BADANIA — DO DRUKU", title_st),
            Paragraph("DIAGNOPLAN — prywatna notatka i checklista (nie zastępuje zapisu w rejestracji ani porady lekarza)", sub_st),
        ]
        meta_tbl = Table(meta_rows, colWidths=[45 * mm, 135 * mm])
        meta_tbl.setStyle(TableStyle([
            ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
            ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#F1F5F9")),
            ("TOPPADDING", (0, 0), (-1, -1), 5),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
            ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ]))
        story.append(meta_tbl)

        milestones = ex_info.get("milestones", {})
        if milestones:
            story.append(Paragraph("Harmonogram — kiedy co zrobić", sec_st))
            sched_rows = [[Paragraph("<b>Kiedy</b>", body_st), Paragraph("<b>Co zrobić</b>", body_st)]]
            for offset in sorted(milestones.keys(), reverse=True):
                sched_rows.append([Paragraph(f"<b>{_fmt_offset(int(offset))}</b>", body_st), Paragraph(str(milestones[offset]), body_st)])
            sched_tbl = Table(sched_rows, colWidths=[52 * mm, 128 * mm])
            sched_tbl.setStyle(TableStyle([
                ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#E6F4F1")),
                ("TOPPADDING", (0, 0), (-1, -1), 5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
                ("LEFTPADDING", (0, 0), (-1, -1), 7),
            ]))
            story.append(sched_tbl)

        checklist = entry.get("checklist", [])
        if checklist:
            story.append(Paragraph("Checklista do odhaczania", sec_st))
            chk_rows = [[Paragraph("<b>Stan</b>", body_st), Paragraph("<b>Zadanie</b>", body_st)]]
            for item in checklist:
                mark = "[X]" if item.get("done") else "[  ]"
                chk_rows.append([Paragraph(mark, body_st), Paragraph(str(item.get("text", "")), body_st)])
            chk_tbl = Table(chk_rows, colWidths=[18 * mm, 162 * mm])
            chk_tbl.setStyle(TableStyle([
                ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#F1F5F9")),
                ("TOPPADDING", (0, 0), (-1, -1), 4.5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 4.5),
                ("LEFTPADDING", (0, 0), (-1, -1), 6),
            ]))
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
    except Exception:
        txt = f"DIAGNOPLAN - {entry.get('exam_short', '')} ({entry.get('date', '')} {entry.get('time', '')})".encode("latin-1", errors="replace")
        stream = b"BT /F1 11 Tf 45 780 Td (" + txt + b") ET"
        return (
            b"%PDF-1.4\n1 0 obj << /Type /Catalog /Pages 2 0 R >> endobj\n"
            b"2 0 obj << /Type /Pages /Kids [3 0 R] /Count 1 >> endobj\n"
            b"3 0 obj << /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] /Contents 4 0 R >> endobj\n"
            b"4 0 obj << /Length " + str(len(stream)).encode("ascii") + b" >> stream\n" + stream + b"\nendstream endobj\n%%EOF\n"
        )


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

        if st.form_submit_button("Zapisz termin i włącz przypomnienia", type="primary", use_container_width=True):
            checklist_items = info["earlier"] + info["day_before"] + info["bring"]
            new_entry = {
                "id": str(uuid.uuid4())[:8],
                "exam_key": ex_key,
                "exam_name": ex["name"],
                "exam_short": ex["short"],
                "icon": ex["icon"],
                "variant": selected_variant,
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

    render_html(
        f"""
        <div class="oled-card">
            <h4>🔬 Na czym polega badanie?</h4>
            <p style="margin:0; line-height:1.5; color:var(--text-soft) !important;">{html.escape(kb['what_is_it'])}</p>
        </div>
        """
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

    cards_html = []
    for item in filtered:
        cards_html.append(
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

    render_html(f'<div class="comp-grid">{"".join(cards_html)}</div>')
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
