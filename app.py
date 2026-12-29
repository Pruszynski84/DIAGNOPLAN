import base64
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
    if "kb_selected_exam" not in st.session_state or st.session_state.kb_selected_exam not in EXAMS:
        st.session_state.kb_selected_exam = next(iter(EXAMS))
    if "theme_mode" not in st.session_state or st.session_state.theme_mode not in THEME_OPTIONS:
        st.session_state.theme_mode = "auto"
    if "comp_category" not in st.session_state or st.session_state.comp_category not in COMPARISON_CATEGORIES:
        st.session_state.comp_category = "all"


def render_referral_box(exam_key: str) -> None:
    kb = KNOWLEDGE_BASE.get(exam_key)
    if not kb:
        return
    cls = "referral-box required" if kb["referral_level"] == "required" else "referral-box"
    icon = "📄" if kb["referral_level"] == "required" else "ℹ️"
    st.markdown(
        f"""
        <div class="{cls}">
            <div class="referral-head">{icon} {kb['referral_short']}</div>
            <div class="referral-text">{kb['referral_details']}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_doctor_notice() -> None:
    st.markdown(
        f"""
        <div class="doctor-notice">
            <strong>👨‍⚕️ Ważna zasada interpretacji wyników</strong>
            {INTERPRETATION_NOTICE}
        </div>
        """,
        unsafe_allow_html=True,
    )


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

    # Przełącznik motywu (domyślnie zgodny z motywem telefonu)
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

    # Górna nawigacja:
    # Rząd 1: Badania | Terminy | Plan (3 równe kolumny)
    # Rząd 2: Baza wiedzy o badaniach (pełna szerokość pod nimi)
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
                <li>Wybierz badanie z kafelków powyżej, sprawdź czy potrzebujesz skierowania oraz dopasuj opcję (np. z kontrastem / bez kontrastu).</li>
                <li>Przejrzyj przygotowanie krok po kroku i wpisz termin, aby wygenerować codzienne przypomnienia i plik do kalendarza (<code>.ics</code>).</li>
                <li>Chcesz dowiedzieć się, na czym polega badanie albo rozszyfrować słówka z opisu radiologa? Zajrzyj do zakładki <strong>📚 Baza wiedzy o badaniach</strong>.</li>
            </ul>
        </div>
        """,
        unsafe_allow_html=True,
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

    st.markdown(
        f"""
        <div class="exam-title-row">
            <img class="exam-title-icon" src="{icon_uri}" alt="{ex['short']}" />
            <div class="exam-title-text">{ex['name']}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Informacja o skierowaniu widoczna od razu przy każdym badaniu
    render_referral_box(ex_key)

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


def render_knowledge_base_home() -> None:
    st.markdown("#### 📚 Baza wiedzy o badaniach")
    st.caption(
        "Kliknij ikonę badania, aby dowiedzieć się, na czym polega, po co się je wykonuje, "
        "jakie są przeciwwskazania, czy potrzebujesz skierowania oraz jak rozumieć pojęcia z opisu."
    )

    render_doctor_notice()

    with st.container():
        st.markdown('<div class="exam-grid-marker"></div>', unsafe_allow_html=True)
        for key, item in EXAMS.items():
            if st.button(item["short"], key=f"kb_tile_{key}", use_container_width=True):
                st.session_state.kb_selected_exam = key
                st.session_state.page = "wiedza_szczegoly"
                st.rerun()

    st.markdown('<hr class="nav-divider">', unsafe_allow_html=True)

    # Szybkie zestawienie skierowań dla wszystkich badań w jednym miejscu
    with st.expander("📄 Czy potrzebuję skierowania? – szybkie zestawienie wszystkich badań"):
        rows_html = []
        for ex_key, ex in EXAMS.items():
            kb = KNOWLEDGE_BASE[ex_key]
            pill_cls = "ref-pill req" if kb["referral_level"] == "required" else "ref-pill"
            short_badge = kb["referral_short"].replace("Skierowanie: ", "")
            rows_html.append(
                f"<tr><td><strong>{ex['short']}</strong></td>"
                f"<td><span class='{pill_cls}'>{short_badge}</span></td></tr>"
            )
        st.markdown(
            f"""
            <table class="ref-table">
                <thead>
                    <tr><th>Badanie</th><th>Wymóg skierowania (NFZ / prywatnie)</th></tr>
                </thead>
                <tbody>{''.join(rows_html)}</tbody>
            </table>
            """,
            unsafe_allow_html=True,
        )

    # Ogólny, przeszukiwalny słowniczek najczęstszych słówek radiologów i lekarzy w wynikach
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
        st.markdown(
            '<div class="oled-card">Nie znaleziono tego pojęcia w ogólnym słowniczku. Sprawdź słowniczek wewnątrz konkretnego badania powyżej albo zapytaj lekarza prowadzącego.</div>',
            unsafe_allow_html=True,
        )
    else:
        items_html = "".join(
            f'<div class="glossary-item"><div class="glossary-term">{term}</div><div class="glossary-def">{desc}</div></div>'
            for term, desc in filtered
        )
        st.markdown(f'<div class="glossary-grid">{items_html}</div>', unsafe_allow_html=True)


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

    st.markdown(
        f"""
        <div class="exam-title-row">
            <img class="exam-title-icon" src="{icon_uri}" alt="{ex['short']}" />
            <div class="exam-title-text">{ex['name']}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Skierowanie na samej górze
    render_referral_box(ex_key)

    # Na czym polega badanie
    st.markdown(
        f"""
        <div class="oled-card">
            <h4>🔬 Na czym polega badanie?</h4>
            <p style="margin:0; line-height:1.5; color:var(--text-soft) !important;">{kb['what_is_it']}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Po co się je robi + Przeciwwskazania (siatka 2 kolumny na PC, 1 na telefonie)
    why_lis = "".join(f"<li>{item}</li>" for item in kb["why_done"])
    contra_lis = "".join(f"<li>{item}</li>" for item in kb["contraindications"])
    st.markdown(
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
        """,
        unsafe_allow_html=True,
    )

    # Najczęstsze słówka w wyniku tego badania
    st.markdown("#### 📖 Najczęstsze pojęcia w wyniku tego badania")
    gloss_html = "".join(
        f'<div class="glossary-item"><div class="glossary-term">{term}</div><div class="glossary-def">{desc}</div></div>'
        for term, desc in kb["glossary"]
    )
    st.markdown(f'<div class="glossary-grid">{gloss_html}</div>', unsafe_allow_html=True)

    # Wyraźna informacja o odpowiedzialności lekarza kierującego za interpretację
    render_doctor_notice()


def render_comparisons_base() -> None:
    st.markdown("#### 🦉 Baza porównań radiologicznych")
    st.caption(
        "Radiolodzy często porównują obrazy na zdjęciach do rzeczy codziennych, zwierząt, ptaków, "
        "natury czy jedzenia (np. mleczna szyba, dziób ptaka, plaster miodu, popcorn). "
        "Poniżej rozszyfrujesz najczęstsze z tych określeń."
    )

    render_doctor_notice()

    # Kafelki z ikonami SVG kategorii porównań
    with st.container():
        st.markdown('<div class="comp-cat-marker"></div>', unsafe_allow_html=True)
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
        st.markdown(
            '<div class="oled-card">Nie znaleziono porównania dla wpisanej frazy. Wyczyść wyszukiwarkę lub wybierz kategorię <strong>Wszystkie</strong>.</div>',
            unsafe_allow_html=True,
        )
        return

    cards_html = []
    for item in filtered:
        cards_html.append(
            f"""
            <div class="comp-card">
                <div class="comp-head">
                    <div>
                        <div class="comp-title">{item['name']}</div>
                        <div class="comp-en">{item['en']}</div>
                    </div>
                    <span class="badge">{item['modality']}</span>
                </div>
                <div class="comp-analogy"><strong>Skojarzenie:</strong> {item['analogy']}</div>
                <div class="comp-meaning"><strong>Co oznacza w opisie:</strong> {item['meaning']}</div>
            </div>
            """
        )

    st.markdown(f'<div class="comp-grid">{"".join(cards_html)}</div>', unsafe_allow_html=True)
    render_doctor_notice()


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
        kb = KNOWLEDGE_BASE.get(entry.get("exam_key", ""), {})
        ref_txt = kb.get("referral_short", "")
        ref_html = f"<div class='card-notes'>📄 {ref_txt}</div>" if ref_txt else ""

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
                {ref_html}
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

    st.markdown(
        '<div class="app-footer">DIAGNOPLAN by Pruszyński 2027 • Narzędzie organizacyjno-edukacyjne dla pacjentów • Za interpretację wyników zawsze odpowiada lekarz kierujący</div>',
        unsafe_allow_html=True,
    )


if __name__ == "__main__":
    main()
