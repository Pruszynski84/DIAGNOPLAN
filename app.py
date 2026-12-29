import base64
import html
import uuid
from datetime import date, datetime, time, timedelta
from pathlib import Path
import streamlit as st

from baza_badan import EXAMS
from baza_porownan import COMPARISON_CATEGORIES, RADIOLOGY_COMPARISONS
from baza_wiedzy import COMMON_RADIOLOGY_GLOSSARY, INTERPRETATION_NOTICE, KNOWLEDGE_BASE
from ikony import get_exam_svg_data_uri, get_variant_svg_data_uri
from logika import (
    build_ics_calendar,
    build_linux_shortcut,
    build_mac_shortcut,
    build_windows_shortcut,
    days_until,
    get_daily_message,
    get_upcoming_exams,
    safe_ics_filename,
    strip_shortcut_param,
)
from pamiec_urzadzenia import (
    init_device_storage_state,
    mark_device_storage_dirty,
    sync_device_storage,
)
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
    if "shortcut_tab" not in st.session_state:
        st.session_state.shortcut_tab = None
    if "show_shortcut_inline" not in st.session_state:
        st.session_state.show_shortcut_inline = False
    if "shortcut_setup_active" not in st.session_state:
        st.session_state.shortcut_setup_active = False
    if "shortcut_init_checked" not in st.session_state:
        st.session_state.shortcut_init_checked = True
        if st.query_params.get("skrot") == "1":
            st.session_state.shortcut_installed = True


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


def _render_shortcut_modal_content() -> None:
    dev = st.session_state.get("device_info", {})
    detected_group = dev.get("platform_group", "iphone")
    if detected_group not in ("iphone", "android", "pc"):
        detected_group = "pc"
    detected_os = dev.get("os_key", "windows")
    detected_label = dev.get("label", "To urządzenie")
    detected_icon = dev.get("icon", "📱")
    app_url = strip_shortcut_param(dev.get("app_url") or "https://diagnoplan.streamlit.app")

    if st.session_state.shortcut_tab not in ("iphone", "android", "pc"):
        st.session_state.shortcut_tab = detected_group
    active_tab = st.session_state.shortcut_tab

    render_html(
        f"""
        <div class="device-pill" style="margin-top:0;">
            <div class="device-pill-icon">{html.escape(detected_icon)}</div>
            <div>
                <strong>Rozpoznane urządzenie: {html.escape(detected_label)}</strong><br>
                Wybierz poniżej swoje urządzenie, aby dodać ikonę <strong>DIAGNOPLAN</strong> na pulpit.
            </div>
        </div>
        """
    )

    tab_defs = [
        ("iphone", "📱 iPhone / iPad"),
        ("android", "🤖 Android"),
        ("pc", "💻 PC / Mac"),
    ]
    with st.container():
        render_html('<div class="shortcut-tabs-marker"></div>')
        for t_key, t_lbl in tab_defs:
            if st.button(
                t_lbl,
                key=f"sc_tab_{t_key}",
                type="primary" if active_tab == t_key else "secondary",
                use_container_width=True,
            ):
                if active_tab != t_key:
                    st.session_state.shortcut_tab = t_key
                    st.rerun()

    if active_tab == "pc":
        if detected_os == "mac":
            primary_label = "⬇️ Pobierz skrót na biurko Mac (DIAGNOPLAN.webloc)"
            primary_data = build_mac_shortcut(app_url)
            primary_file = "DIAGNOPLAN.webloc"
            primary_mime = "application/xml"
            save_hint = "Zapisz pobrany plik <strong>DIAGNOPLAN.webloc</strong> na Biurku (Desktop) — dwukrotne kliknięcie od razu otworzy aplikację."
        elif detected_os == "linux":
            primary_label = "⬇️ Pobierz skrót na pulpit Linux (DIAGNOPLAN.desktop)"
            primary_data = build_linux_shortcut(app_url)
            primary_file = "DIAGNOPLAN.desktop"
            primary_mime = "application/x-desktop"
            save_hint = "Zapisz plik <strong>DIAGNOPLAN.desktop</strong> na Pulpicie i zezwól na uruchamianie (klik prawym → Zezwól na uruchamianie)."
        else:
            primary_label = "⬇️ Pobierz skrót na pulpit Windows (DIAGNOPLAN.url)"
            primary_data = build_windows_shortcut(app_url)
            primary_file = "DIAGNOPLAN.url"
            primary_mime = "application/internet-shortcut"
            save_hint = "Przeciągnij lub zapisz pobrany plik <strong>DIAGNOPLAN.url</strong> na Pulpit — kliknięcie od razu uruchomi DIAGNOPLAN."

        st.download_button(
            label=primary_label,
            data=primary_data,
            file_name=primary_file,
            mime=primary_mime,
            use_container_width=True,
            key="dl_shortcut_primary",
        )

        render_html(
            f"""
            <div class="shortcut-step-list">
                <div class="shortcut-step">
                    <div class="shortcut-num">1</div>
                    <div class="shortcut-step-text">Kliknij przycisk powyżej, aby pobrać gotowy plik skrótu.</div>
                </div>
                <div class="shortcut-step">
                    <div class="shortcut-num">2</div>
                    <div class="shortcut-step-text">{save_hint}</div>
                </div>
                <div class="shortcut-step">
                    <div class="shortcut-num">3</div>
                    <div class="shortcut-step-text"><strong>Alternatywa w Chrome / Edge:</strong> kliknij <strong>⋮</strong> w prawym górnym rogu przeglądarki → <strong>Przesyłaj, zapisuj i udostępniaj</strong> → <strong>Utwórz skrót</strong> (zaznacz <em>Otwórz jako okno</em>).</div>
                </div>
            </div>
            """
        )

        with st.expander("Pobierz skrót dla innego systemu (Windows / Mac / Linux)"):
            c1, c2, c3 = st.columns(3)
            with c1:
                st.download_button(
                    "🪟 Windows (.url)",
                    data=build_windows_shortcut(app_url),
                    file_name="DIAGNOPLAN.url",
                    mime="application/internet-shortcut",
                    use_container_width=True,
                    key="dl_sc_win",
                )
            with c2:
                st.download_button(
                    "🍎 macOS (.webloc)",
                    data=build_mac_shortcut(app_url),
                    file_name="DIAGNOPLAN.webloc",
                    mime="application/xml",
                    use_container_width=True,
                    key="dl_sc_mac",
                )
            with c3:
                st.download_button(
                    "🐧 Linux (.desktop)",
                    data=build_linux_shortcut(app_url),
                    file_name="DIAGNOPLAN.desktop",
                    mime="application/x-desktop",
                    use_container_width=True,
                    key="dl_sc_lin",
                )

    elif active_tab == "iphone":
        render_html(
            """
            <div class="shortcut-note">
                <strong>Bezpieczeństwo iOS:</strong> Apple nie pozwala stronom internetowym samoczynnie dodawać ikon — wystarczy jednak 3-sekundowe potwierdzenie w Safari, aby DIAGNOPLAN działał na pełnym ekranie jak zwykła aplikacja.
            </div>
            <div class="shortcut-step-list">
                <div class="shortcut-step">
                    <div class="shortcut-num">1</div>
                    <div class="shortcut-step-text">Upewnij się, że strona jest otwarta w przeglądarce <strong>Safari</strong> (jeśli otworzyłeś link z WhatsAppa lub Messengera, kliknij najpierw <em>Otwórz w Safari</em> lub skopiuj link poniżej).</div>
                </div>
                <div class="shortcut-step">
                    <div class="shortcut-num">2</div>
                    <div class="shortcut-step-text">Stuknij ikonę <strong>Udostępnij</strong> na dolnym pasku Safari (kwadrat ze strzałką w górę <strong>⬆️</strong>).</div>
                </div>
                <div class="shortcut-step">
                    <div class="shortcut-num">3</div>
                    <div class="shortcut-step-text">Przewiń menu w dół, stuknij <strong>➕ Do ekranu początkowego</strong>, a potem <strong>Dodaj</strong> w prawym górnym rogu.</div>
                </div>
            </div>
            """
        )

    else:  # android
        render_html(
            """
            <div class="shortcut-note">
                <strong>Bezpieczeństwo Androida:</strong> przeglądarka wymaga jednego potwierdzenia użytkownika, aby przypiąć ikonę DIAGNOPLAN do ekranu głównego.
            </div>
            <div class="shortcut-step-list">
                <div class="shortcut-step">
                    <div class="shortcut-num">1</div>
                    <div class="shortcut-step-text">Otwórz aplikację w przeglądarce <strong>Chrome</strong> lub <strong>Samsung Internet</strong> (jeśli otworzyłeś link w Messengerze/WhatsAppie, wybierz <em>Otwórz w przeglądarce</em>).</div>
                </div>
                <div class="shortcut-step">
                    <div class="shortcut-num">2</div>
                    <div class="shortcut-step-text">Stuknij menu w rogu ekranu: <strong>⋮</strong> (Chrome) lub <strong>≡</strong> (Samsung Internet).</div>
                </div>
                <div class="shortcut-step">
                    <div class="shortcut-num">3</div>
                    <div class="shortcut-step-text">Wybierz <strong>Dodaj do ekranu głównego</strong> (lub <strong>Utwórz skrót / Zainstaluj</strong>) i zatwierdź przyciskiem <strong>Dodaj</strong>.</div>
                </div>
            </div>
            """
        )

    render_html(
        """
        <div class="shortcut-note" style="margin-bottom:8px;">
            <strong>Automatyczne ukrywanie ikony:</strong> po zapisaniu skrótu na pulpicie i pierwszym uruchomieniu aplikacji z tej nowej ikony, przycisk <em>Skrót na pulpit</em> zniknie automatycznie z tego urządzenia.
        </div>
        """
    )

    st.caption("Czysty adres aplikacji (kliknij ikonę kopiowania po prawej, jeśli chcesz wkleić go w Safari lub Chrome):")
    st.code(app_url, language=None)


_TOP_DIALOG_DECORATOR = getattr(st, "dialog", None) or getattr(st, "experimental_dialog", None)

if _TOP_DIALOG_DECORATOR is not None:

    @_TOP_DIALOG_DECORATOR("📲 Utwórz skrót DIAGNOPLAN na pulpicie")
    def open_shortcut_dialog() -> None:
        _render_shortcut_modal_content()

else:

    def open_shortcut_dialog() -> None:
        st.session_state.show_shortcut_inline = not st.session_state.show_shortcut_inline
        st.rerun()


def render_logo() -> None:
    light_b64 = _load_logo_b64("logo_light.png")
    dark_b64 = _load_logo_b64("logo_dark.png")

    if light_b64 and dark_b64:
        render_html(
            f"""
            <div class="logo-header">
                <img class="logo-img logo-light" src="data:image/png;base64,{light_b64}" alt="DIAGNOPLAN by Pruszyński 2027" />
                <img class="logo-img logo-dark" src="data:image/png;base64,{dark_b64}" alt="DIAGNOPLAN by Pruszyński 2027" />
            </div>
            """
        )
    else:
        render_html(
            """
            <div class="logo-header" style="flex-direction:column; text-align:center;">
                <div style="font-size:28px; font-weight:800; letter-spacing:0.6px;">
                    DIAGNO<span style="color:var(--accent);">PLAN</span>
                </div>
                <div style="font-size:13px; color:var(--text-muted); margin-top:2px;">
                    by Pruszyński 2027
                </div>
            </div>
            """
        )


def render_header(upcoming: list[dict]) -> None:
    # Prawy górny róg: ikonka "Skrót na pulpit" widoczna TYLKO dopóki skrót nie został dodany i użyty na tym urządzeniu
    if not st.session_state.get("shortcut_installed", False):
        with st.container():
            render_html('<div class="shortcut-bar-marker"></div>')
            if st.button(
                "Skrót na pulpit",
                key="top_shortcut_btn",
                help="Utwórz skrót do aplikacji DIAGNOPLAN na pulpicie iPhone'a, Androida lub PC",
            ):
                dev = st.session_state.get("device_info", {})
                st.session_state.shortcut_tab = dev.get("platform_group", "iphone")
                # Tymczasowo dopisujemy ?skrot=1 w pasku adresu na czas tworzenia skrótu w Safari / Chrome,
                # żeby zapisana ikona na ekranie głównym od razu uruchamiała tryb ze schowanym przyciskiem.
                st.session_state.shortcut_setup_active = True
                st.query_params["skrot"] = "1"
                open_shortcut_dialog()

        if _TOP_DIALOG_DECORATOR is None and st.session_state.get("show_shortcut_inline"):
            with st.container(border=True):
                _render_shortcut_modal_content()
                if st.button("Zamknij", key="close_shortcut_inline", use_container_width=True):
                    st.session_state.show_shortcut_inline = False
                    st.session_state.shortcut_setup_active = False
                    st.query_params.pop("skrot", None)
                    st.rerun()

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
    # Rząd 2: Baza wiedzy o badaniach
    # Rząd 3: Baza porównań radiologicznych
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

    st.markdown("#### 📅 Ustaw termin i codzienne przypomnienia")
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
            clinic = st.text_input("Pracownia / szpital (opcjonalnie)", placeholder="np. Zakład Diagnostyki Obrazowej")
        with col_n:
            notes = st.text_input("Własne notatki (opcjonalnie)", placeholder="np. nazwa preparatu, tel. do rejestracji")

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
            st.session_state.saved_exams.append(new_entry)
            st.session_state.deleted_notice = None
            st.session_state.confirm_delete_id = None
            mark_device_storage_dirty()
            st.session_state.page = "moje"
            st.rerun()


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

    for entry in st.session_state.saved_exams:
        d_left = days_until(entry["date"])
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

        # Checklista zawsze rozwinięta od razu po zapisaniu badania
        with st.expander(f"✅ Checklista przygotowania ({entry['exam_short']} – {entry['date']})", expanded=True):
            changed = False
            for c_idx, item in enumerate(checklist):
                val = st.checkbox(item["text"], value=item["done"], key=f"chk_{entry['id']}_{c_idx}")
                if val != item["done"]:
                    entry["checklist"][c_idx]["done"] = val
                    changed = True
            if changed:
                mark_device_storage_dirty()
                st.rerun()

            if st.button("🗑️ Usuń badanie", key=f"del_{entry['id']}", use_container_width=True):
                open_delete_dialog(entry["id"])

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

    labels = [f"{e['exam_short']} ({e['date']})" for e in upcoming]
    chosen_idx = st.selectbox("Wybierz badanie:", range(len(upcoming)), format_func=lambda i: labels[i])
    entry = upcoming[chosen_idx]
    target_date = datetime.strptime(entry["date"], "%Y-%m-%d").date()

    st.caption(f"Codzienne powiadomienia ustawione na godz. {entry['reminder_time']}")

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


def main() -> None:
    init_state()
    sync_device_storage(set(THEME_OPTIONS.keys()))

    # Jeśli użytkownik otworzył okno tworzenia skrótu i zamknął je bez dodawania skrótu na pulpit,
    # usuwamy tymczasowy parametr ?skrot=1, aby ikona nadal była widoczna aż do faktycznego dodania skrótu.
    if st.session_state.get("shortcut_setup_active") and not st.session_state.get("show_shortcut_inline"):
        st.session_state.shortcut_setup_active = False
        if not st.session_state.get("shortcut_installed", False):
            st.query_params.pop("skrot", None)
    active_exam = st.session_state.selected_exam if st.session_state.page == "szczegoly" else None
    st.markdown(get_css(st.session_state.theme_mode, active_exam), unsafe_allow_html=True)
    upcoming = get_upcoming_exams(st.session_state.saved_exams)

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
    elif st.session_state.page == "moje":
        render_my_exams()
    elif st.session_state.page == "przypomnienia":
        render_reminders_timeline(upcoming)

    render_html(
        '<div class="app-footer">DIAGNOPLAN by Pruszyński 2027 • Dane zapisywane wyłącznie w pamięci Twojego urządzenia • Za interpretację wyników zawsze odpowiada lekarz kierujący</div>'
    )


if __name__ == "__main__":
    main()
