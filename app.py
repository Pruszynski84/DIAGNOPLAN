import base64
import uuid
from datetime import date, datetime, time, timedelta
from pathlib import Path
import streamlit as st

from baza_badan import EXAMS
from ikony import get_exam_svg_data_uri, get_variant_svg_data_uri
from logika import (
    build_ics_calendar,
    days_until,
    get_daily_message,
    get_upcoming_exams,
    load_saved_exams,
    save_exams,
)
from style import get_css

st.set_page_config(
    page_title="DIAGNOPLAN by Pruszyński 2027",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="collapsed",
)

THEME_OPTIONS = {
    "auto": "📱 Telefon",
    "light": "☀️ Jasny",
    "dark": "🌙 Ciemny",
}


@st.cache_data
def _load_logo_b64(filename: str) -> str:
    base_dir = Path(__file__).resolve().parent
    for candidate in (base_dir / filename, base_dir / "assets" / filename):
        if candidate.exists():
            return base64.b64encode(candidate.read_bytes()).decode("ascii")
    return ""


def init_state() -> None:
    if "saved_exams" not in st.session_state:
        st.session_state.saved_exams = load_saved_exams()
    if "page" not in st.session_state:
        st.session_state.page = "badania"
    if "selected_exam" not in st.session_state or st.session_state.selected_exam not in EXAMS:
        st.session_state.selected_exam = next(iter(EXAMS))
    if "theme_mode" not in st.session_state or st.session_state.theme_mode not in THEME_OPTIONS:
        st.session_state.theme_mode = "auto"


def render_logo() -> None:
    light_b64 = _load_logo_b64("logo_light.png")
    dark_b64 = _load_logo_b64("logo_dark.png")

    if light_b64 and dark_b64:
        st.markdown(
            f"""
            <div class="logo-header">
                <img class="logo-img logo-light" src="data:image/png;base64,{light_b64}" alt="DIAGNOPLAN by Pruszyński 2027" />
                <img class="logo-img logo-dark" src="data:image/png;base64,{dark_b64}" alt="DIAGNOPLAN by Pruszyński 2027" />
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            """
            <div class="logo-header" style="flex-direction:column; text-align:center;">
                <div style="font-size:28px; font-weight:800; letter-spacing:0.6px;">
                    DIAGNO<span style="color:var(--accent);">PLAN</span>
                </div>
                <div style="font-size:13px; color:var(--text-muted); margin-top:2px;">
                    by Pruszyński 2027
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )


def render_header(upcoming: list[dict]) -> None:
    render_logo()

    # Kompaktowy przełącznik motywu w formie ikonowych pigułek (domyślnie jak w telefonie)
    with st.container():
        st.markdown('<div class="theme-grid-marker"></div>', unsafe_allow_html=True)
        for t_key, t_label in THEME_OPTIONS.items():
            if st.button(
                t_label,
                key=f"theme_btn_{t_key}",
                type="primary" if st.session_state.theme_mode == t_key else "secondary",
                use_container_width=True,
            ):
                if st.session_state.theme_mode != t_key:
                    st.session_state.theme_mode = t_key
                    st.rerun()

    # Górna nawigacja: zawsze w 1 kompaktowym rzędzie (3 przyciski obok siebie)
    with st.container():
        st.markdown('<div class="nav-grid-marker"></div>', unsafe_allow_html=True)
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

    st.markdown('<hr class="nav-divider">', unsafe_allow_html=True)

    if upcoming:
        nxt = upcoming[0]
        d_left = days_until(nxt["date"])
        msg, _ = get_daily_message(nxt["exam_key"], nxt["variant"], d_left)
        when_txt = "DZISIAJ" if d_left == 0 else ("JUTRO" if d_left == 1 else f"ZA {d_left} DNI")
        st.markdown(
            f"""
            <div class="ios-push">
                <div class="ios-push-top">
                    <span>🔔 NAJBLIŻSZE PRZYPOMNIENIE</span>
                    <span>Codziennie o {nxt['reminder_time']}</span>
                </div>
                <div class="ios-push-title">{nxt['exam_short']} ({when_txt}) – {nxt['date']} godz. {nxt['time']}</div>
                <div class="ios-push-body">{msg}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )


def render_exams_grid() -> None:
    st.markdown("#### Wybierz zaplanowane badanie")

    # Siatka CSS Grid: 2 kafelki w rzędzie na telefonie, 3 na tablecie, 4 na PC
    with st.container():
        st.markdown('<div class="exam-grid-marker"></div>', unsafe_allow_html=True)
        for key, item in EXAMS.items():
            if st.button(item["short"], key=f"tile_{key}", use_container_width=True):
                st.session_state.selected_exam = key
                st.session_state.page = "szczegoly"
                st.rerun()

    st.markdown(
        """
        <div class="oled-card" style="margin-top: 16px;">
            <h4>Jak korzystać z DiagnoPlanu?</h4>
            <ul>
                <li>Wybierz rodzaj badania z kafelków powyżej, a następnie kliknij odpowiednią opcję (np. z kontrastem / bez kontrastu).</li>
                <li>Sprawdź instrukcję przygotowania podzieloną na etapy i listę rzeczy do zabrania.</li>
                <li>Wpisz termin – aplikacja rozpisze codzienne przypomnienia i przygotuje plik do kalendarza (<code>.ics</code>).</li>
            </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_exam_details() -> None:
    ex_key = st.session_state.selected_exam
    ex = EXAMS[ex_key]
    icon_uri = get_exam_svg_data_uri(ex_key)

    if st.button("← Wróć do listy badań"):
        st.session_state.page = "badania"
        st.rerun()

    st.markdown(
        f"""
        <div class="exam-title-row">
            <img class="exam-title-icon" src="{icon_uri}" alt="{ex['short']}" />
            <div class="exam-title-text">{ex['name']}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    variant_names = list(ex["variants"].keys())
    state_var_key = f"selected_variant_{ex_key}"
    if state_var_key not in st.session_state or st.session_state[state_var_key] not in variant_names:
        st.session_state[state_var_key] = variant_names[0]
    selected_variant = st.session_state[state_var_key]

    if len(variant_names) > 1:
        st.markdown(
            '<div class="variant-section-label">Wybierz opcję badania (kliknij kafelek):</div>',
            unsafe_allow_html=True,
        )
        grid_cls = "variant-grid-2" if len(variant_names) == 2 else "variant-grid-3"
        with st.container():
            st.markdown(
                f'<div class="variant-grid-marker {grid_cls}"></div>',
                unsafe_allow_html=True,
            )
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
        st.markdown(
            f"""
            <div class="single-variant-card">
                <img class="single-variant-icon" src="{v_icon_uri}" alt="{v_title}" />
                <div>
                    <div class="single-variant-title">✓ {v_title}</div>
                    <div class="single-variant-desc">{v_desc}</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    info = ex["variants"][selected_variant]

    def card_html(title: str, items: list[str]) -> str:
        lis = "".join(f"<li>{txt}</li>" for txt in items)
        return f'<div class="oled-card"><h4>{title}</h4><ul>{lis}</ul></div>'

    grid_html = (
        '<div class="prep-grid">'
        + card_html("📌 Co zrobić wcześniej", info["earlier"])
        + card_html("🌙 Dzień przed badaniem", info["day_before"])
        + card_html("☀️ W dniu badania", info["exam_day"])
        + card_html("🎒 Co zabrać ze sobą", info["bring"])
        + "</div>"
    )
    st.markdown(grid_html, unsafe_allow_html=True)

    st.markdown(
        """
        <div class="disclaimer">
            <strong>Ważne:</strong> O modyfikacji lub odstawieniu leków zawsze decyduje lekarz.
            Zalecenia otrzymane bezpośrednio z Twojej pracowni mają pierwszeństwo przed ogólną instrukcją.
        </div>
        """,
        unsafe_allow_html=True,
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
            save_exams(st.session_state.saved_exams)
            st.session_state.page = "moje"
            st.rerun()


def render_my_exams() -> None:
    st.markdown("#### Moje zaplanowane badania")

    if not st.session_state.saved_exams:
        st.markdown(
            '<div class="oled-card">Brak zapisanych badań. Przejdź do zakładki <strong>Badania</strong> i dodaj swój termin.</div>',
            unsafe_allow_html=True,
        )
        return

    for idx, entry in enumerate(st.session_state.saved_exams):
        d_left = days_until(entry["date"])
        if d_left < 0:
            badge_html = '<span class="badge badge-done">Zakończone</span>'
        elif d_left == 0:
            badge_html = '<span class="badge badge-urgent">DZISIAJ!</span>'
        elif d_left <= 2:
            badge_html = f'<span class="badge badge-urgent">Za {d_left} dni</span>'
        else:
            badge_html = f'<span class="badge">Za {d_left} dni</span>'

        done_cnt = sum(1 for c in entry["checklist"] if c["done"])
        total_cnt = len(entry["checklist"])
        clinic_html = f"<div class='card-clinic'>🏥 {entry['clinic']}</div>" if entry.get("clinic") else ""
        notes_html = f"<div class='card-notes'>📝 {entry['notes']}</div>" if entry.get("notes") else ""
        icon_uri = get_exam_svg_data_uri(entry.get("exam_key", ""))

        st.markdown(
            f"""
            <div class="oled-card">
                <div style="display:flex; justify-content:space-between; align-items:center; gap:10px; flex-wrap:wrap;">
                    <div class="card-exam-head">
                        <img class="card-exam-icon" src="{icon_uri}" alt="{entry['exam_short']}" />
                        <strong>{entry['exam_short']} • {entry['variant']}</strong>
                    </div>
                    {badge_html}
                </div>
                <div class="card-meta">
                    📅 {entry['date']} o godz. {entry['time']} &nbsp;|&nbsp; 🔔 Przypomnienie codziennie o {entry['reminder_time']}
                </div>
                {clinic_html}
                {notes_html}
                <div class="card-progress">
                    Postęp przygotowania: {done_cnt}/{total_cnt}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        with st.expander(f"Checklista i kalendarz ({entry['exam_short']} – {entry['date']})"):
            changed = False
            for c_idx, item in enumerate(entry["checklist"]):
                val = st.checkbox(item["text"], value=item["done"], key=f"chk_{entry['id']}_{c_idx}")
                if val != item["done"]:
                    entry["checklist"][c_idx]["done"] = val
                    changed = True
            if changed:
                save_exams(st.session_state.saved_exams)
                st.rerun()

            c_ics, c_del = st.columns([3, 1])
            with c_ics:
                st.download_button(
                    label="📲 Dodaj codzienne przypomnienia do kalendarza (.ics)",
                    data=build_ics_calendar(entry),
                    file_name=f"diagnoplan_{entry['exam_short'].lower().replace(' ', '_')}_{entry['date']}.ics",
                    mime="text/calendar",
                    use_container_width=True,
                    key=f"ics_{entry['id']}",
                )
            with c_del:
                if st.button("🗑️ Usuń", key=f"del_{entry['id']}", use_container_width=True):
                    st.session_state.saved_exams.pop(idx)
                    save_exams(st.session_state.saved_exams)
                    st.rerun()


def render_reminders_timeline(upcoming: list[dict]) -> None:
    st.markdown("#### Oś codziennych przypomnień")

    if not upcoming:
        st.markdown(
            '<div class="oled-card">Brak nadchodzących badań. Dodaj termin, a tutaj pojawi się codzienny plan powiadomień dzień po dniu.</div>',
            unsafe_allow_html=True,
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
        row_cls = "timeline-row critical" if is_critical else "timeline-row"

        st.markdown(
            f"""
            <div class="{row_cls}">
                <div class="timeline-day">{day_label}<br><span>-{d_left} dni</span></div>
                <div class="timeline-text">{msg}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        cur += timedelta(days=1)
        shown += 1

    if (target_date - date.today()).days >= max_days:
        st.caption("Wyświetlono najbliższe 14 dni. Pełny zestaw powiadomień pobierzesz plikiem .ics w zakładce Terminy.")


def main() -> None:
    init_state()
    active_exam = st.session_state.selected_exam if st.session_state.page == "szczegoly" else None
    st.markdown(get_css(st.session_state.theme_mode, active_exam), unsafe_allow_html=True)
    upcoming = get_upcoming_exams(st.session_state.saved_exams)

    render_header(upcoming)

    if st.session_state.page == "badania":
        render_exams_grid()
    elif st.session_state.page == "szczegoly":
        render_exam_details()
    elif st.session_state.page == "moje":
        render_my_exams()
    elif st.session_state.page == "przypomnienia":
        render_reminders_timeline(upcoming)

    st.markdown(
        '<div class="app-footer">DIAGNOPLAN by Pruszyński 2027 • Narzędzie organizacyjno-edukacyjne dla pacjentów</div>',
        unsafe_allow_html=True,
    )


if __name__ == "__main__":
    main()
