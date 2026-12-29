import uuid
from datetime import date, datetime, time, timedelta
import streamlit as st

from baza_badan import EXAMS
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
    page_title="DIAGNOPLAN by Łukasz Pruszynski",
    page_icon="🩺",
    layout="centered",
    initial_sidebar_state="collapsed",
)

THEME_OPTIONS = {
    "auto": "📱 Telefon",
    "light": "☀️ Jasny",
    "dark": "🌙 Ciemny",
}


def init_state() -> None:
    if "saved_exams" not in st.session_state:
        st.session_state.saved_exams = load_saved_exams()
    if "page" not in st.session_state:
        st.session_state.page = "badania"
    if "selected_exam" not in st.session_state or st.session_state.selected_exam not in EXAMS:
        st.session_state.selected_exam = next(iter(EXAMS))
    if "theme_mode" not in st.session_state or st.session_state.theme_mode not in THEME_OPTIONS:
        st.session_state.theme_mode = "auto"


def render_header(upcoming: list[dict]) -> None:
    st.markdown(
        """
        <div class="app-brand">
            <div class="app-title">DIAGNOPLAN</div>
            <div class="app-sub">by Łukasz Pruszynski</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Kompaktowy wybór motywu (domyślnie zgodny z motywem telefonu)
    theme_keys = list(THEME_OPTIONS.keys())
    selected_theme = st.radio(
        "Motyw",
        options=theme_keys,
        format_func=lambda k: THEME_OPTIONS[k],
        index=theme_keys.index(st.session_state.theme_mode),
        horizontal=True,
        label_visibility="collapsed",
        key="theme_selector",
    )
    if selected_theme != st.session_state.theme_mode:
        st.session_state.theme_mode = selected_theme
        st.rerun()

    if upcoming:
        nxt = upcoming[0]
        d_left = days_until(nxt["date"])
        msg, _ = get_daily_message(nxt["exam_key"], nxt["variant"], d_left)
        when_txt = "DZISIAJ" if d_left == 0 else ("JUTRO" if d_left == 1 else f"ZA {d_left} DNI")
        st.markdown(
            f"""
            <div class="ios-push">
                <div class="ios-push-top">
                    <span>🔔 DIAGNOPLAN • PRZYPOMNIENIE</span>
                    <span>{nxt['reminder_time']}</span>
                </div>
                <div class="ios-push-title">{nxt['exam_short']} ({when_txt}) – {nxt['date']} godz. {nxt['time']}</div>
                <div class="ios-push-body">{msg}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )


def render_exams_grid() -> None:
    st.markdown("##### Wybierz zaplanowane badanie")
    exam_keys = list(EXAMS.keys())

    for i in range(0, len(exam_keys), 2):
        row_keys = exam_keys[i : i + 2]
        if len(row_keys) == 2:
            c1, c2 = st.columns(2)
            cols = [c1, c2]
        else:
            cols = [st.container()]

        for col, key in zip(cols, row_keys):
            item = EXAMS[key]
            with col:
                if st.button(f"{item['icon']} {item['short']}", key=f"tile_{key}", use_container_width=True):
                    st.session_state.selected_exam = key
                    st.session_state.page = "szczegoly"
                    st.rerun()

    st.markdown(
        """
        <div class="oled-card" style="margin-top: 10px;">
            <h4>Jak to działa?</h4>
            <ul>
                <li>Kliknij rodzaj badania i wybierz jego wariant.</li>
                <li>Sprawdź instrukcję przygotowania krok po kroku.</li>
                <li>Wpisz termin – aplikacja rozpisze codzienne przypomnienia.</li>
            </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_exam_details() -> None:
    ex_key = st.session_state.selected_exam
    ex = EXAMS[ex_key]

    if st.button("← Wróć do listy badań"):
        st.session_state.page = "badania"
        st.rerun()

    st.markdown(f"### {ex['icon']} {ex['name']}")
    variant_names = list(ex["variants"].keys())
    if len(variant_names) > 1:
        use_horizontal = all(len(v) <= 22 for v in variant_names)
        selected_variant = st.radio(
            "Wybierz rodzaj / wariant badania:",
            variant_names,
            horizontal=use_horizontal,
            key=f"var_{ex_key}",
        )
    else:
        selected_variant = variant_names[0]
        st.markdown(
            f'<div style="margin-bottom:10px;"><span class="badge">{selected_variant}</span></div>',
            unsafe_allow_html=True,
        )

    info = ex["variants"][selected_variant]

    def section(title: str, items: list[str]) -> None:
        lis = "".join(f"<li>{txt}</li>" for txt in items)
        st.markdown(f'<div class="oled-card"><h4>{title}</h4><ul>{lis}</ul></div>', unsafe_allow_html=True)

    section("📌 Co zrobić wcześniej", info["earlier"])
    section("🌙 Dzień przed badaniem", info["day_before"])
    section("☀️ W dniu badania", info["exam_day"])
    section("🎒 Co zabrać ze sobą", info["bring"])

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
        col_d, col_t = st.columns(2)
        with col_d:
            exam_date = st.date_input("Data badania", value=date.today() + timedelta(days=7), min_value=date.today())
        with col_t:
            exam_time = st.time_input("Godzina badania", value=time(9, 0))

        reminder_time = st.time_input("Godzina codziennego przypomnienia", value=time(8, 30))
        clinic = st.text_input("Pracownia / szpital (opcjonalnie)", placeholder="np. Zakład Diagnostyki Obrazowej")
        notes = st.text_area("Własne notatki (opcjonalnie)", placeholder="np. nazwa preparatu, numer do rejestracji")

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
    st.markdown("##### Moje zaplanowane badania")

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

        st.markdown(
            f"""
            <div class="oled-card">
                <div style="display:flex; justify-content:space-between; align-items:center; gap:8px;">
                    <strong>{entry['icon']} {entry['exam_short']} • {entry['variant']}</strong>
                    {badge_html}
                </div>
                <div class="card-meta">
                    📅 {entry['date']} o godz. {entry['time']} &nbsp;|&nbsp; 🔔 {entry['reminder_time']}/dzień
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

            st.download_button(
                label="📲 Dodaj codzienne przypomnienia do kalendarza (.ics)",
                data=build_ics_calendar(entry),
                file_name=f"diagnoplan_{entry['exam_short'].lower().replace(' ', '_')}_{entry['date']}.ics",
                mime="text/calendar",
                use_container_width=True,
                key=f"ics_{entry['id']}",
            )

            if st.button("🗑️ Usuń to badanie", key=f"del_{entry['id']}", use_container_width=True):
                st.session_state.saved_exams.pop(idx)
                save_exams(st.session_state.saved_exams)
                st.rerun()


def render_reminders_timeline(upcoming: list[dict]) -> None:
    st.markdown("##### Oś codziennych przypomnień")

    if not upcoming:
        st.markdown(
            '<div class="oled-card">Brak nadchodzących badań. Dodaj termin, a tutaj pojawi się codzienny plan powiadomień dzień po dniu.</div>',
            unsafe_allow_html=True,
        )
        return

    labels = [f"{e['icon']} {e['exam_short']} ({e['date']})" for e in upcoming]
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


def render_tab_bar() -> None:
    st.markdown('<hr class="tab-divider">', unsafe_allow_html=True)
    t1, t2, t3 = st.columns(3)
    with t1:
        if st.button(
            "🩺 Badania",
            type="primary" if st.session_state.page in ("badania", "szczegoly") else "secondary",
            use_container_width=True,
        ):
            st.session_state.page = "badania"
            st.rerun()
    with t2:
        count_txt = f" ({len(st.session_state.saved_exams)})" if st.session_state.saved_exams else ""
        if st.button(
            f"📅 Terminy{count_txt}",
            type="primary" if st.session_state.page == "moje" else "secondary",
            use_container_width=True,
        ):
            st.session_state.page = "moje"
            st.rerun()
    with t3:
        if st.button(
            "🔔 Plan",
            type="primary" if st.session_state.page == "przypomnienia" else "secondary",
            use_container_width=True,
        ):
            st.session_state.page = "przypomnienia"
            st.rerun()

    st.markdown('<div class="home-bar"></div>', unsafe_allow_html=True)


def main() -> None:
    init_state()
    st.markdown(get_css(st.session_state.theme_mode), unsafe_allow_html=True)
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

    render_tab_bar()


if __name__ == "__main__":
    main()
