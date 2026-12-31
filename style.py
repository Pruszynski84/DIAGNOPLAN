import re

from baza_badan import EXAMS
from baza_porownan import COMPARISON_CATEGORIES
from ikony import get_exam_svg_data_uri, get_variant_svg_data_uri

LIGHT_VARS = """
    color-scheme: light;
    --outer-bg: linear-gradient(180deg, #F1F5F9 0%, #E8EEF5 100%);
    --bg: #FFFFFF;
    --container-border: #E2E8F0;
    --container-shadow: 0 20px 50px rgba(15, 40, 64, 0.08);
    --card-bg: #F8FAFC;
    --card-border: #E2E8F0;
    --card-shadow: 0 2px 10px rgba(15, 40, 64, 0.05);
    --btn-bg: #FFFFFF;
    --btn-border: #D8E2EC;
    --btn-hover: #EDF7F6;
    --btn-text: #0F2840;
    --text: #0F2840;
    --text-muted: #5B6E82;
    --text-soft: #2D4054;
    --accent: #0F9085;
    --accent-grad: linear-gradient(135deg, #0F9085, #0B7269);
    --accent-soft-bg: #EAF8F6;
    --accent-text: #0B7269;
    --push-bg: #F0FDFA;
    --push-border: #99F6E4;
    --input-bg: #FFFFFF;
    --input-border: #CBD5E1;
    --disclaimer-bg: #FFFBEB;
    --disclaimer-text: #92400E;
    --disclaimer-border: #F59E0B;
    --hr-color: #E2E8F0;
    --badge-bg: rgba(15, 144, 133, 0.12);
    --badge-text: #0B7269;
    --badge-border: rgba(15, 144, 133, 0.30);
    --urgent-bg: rgba(245, 158, 11, 0.14);
    --urgent-text: #B45309;
    --urgent-border: rgba(245, 158, 11, 0.35);
    --done-bg: rgba(16, 185, 129, 0.14);
    --done-text: #047857;
    --done-border: rgba(16, 185, 129, 0.35);
    --crit-bg: rgba(15, 144, 133, 0.08);
    --crit-border: rgba(15, 144, 133, 0.45);
    --logo-light-display: block;
    --logo-dark-display: none;
"""

DARK_VARS = """
    color-scheme: dark;
    --outer-bg: radial-gradient(circle at top, #0E1A2B 0%, #070B12 60%, #030508 100%);
    --bg: #0B1018;
    --container-border: #1C2636;
    --container-shadow: 0 24px 70px rgba(0, 0, 0, 0.72);
    --card-bg: #121926;
    --card-border: #1F2B3D;
    --card-shadow: none;
    --btn-bg: #141D2B;
    --btn-border: #253347;
    --btn-hover: #192638;
    --btn-text: #F5F7FA;
    --text: #F5F7FA;
    --text-muted: #94A3B8;
    --text-soft: #CBD5E1;
    --accent: #2DD4BF;
    --accent-grad: linear-gradient(135deg, #14B8A6, #0F9085);
    --accent-soft-bg: rgba(45, 212, 191, 0.12);
    --accent-text: #2DD4BF;
    --push-bg: rgba(20, 32, 46, 0.94);
    --push-border: rgba(45, 212, 191, 0.28);
    --input-bg: #141D2B;
    --input-border: #263549;
    --disclaimer-bg: rgba(255, 159, 10, 0.09);
    --disclaimer-text: #E5C99B;
    --disclaimer-border: #FF9F0A;
    --hr-color: #1F2B3D;
    --badge-bg: rgba(45, 212, 191, 0.14);
    --badge-text: #5EEAD4;
    --badge-border: rgba(45, 212, 191, 0.34);
    --urgent-bg: rgba(255, 159, 10, 0.18);
    --urgent-text: #FFB340;
    --urgent-border: rgba(255, 159, 10, 0.40);
    --done-bg: rgba(48, 209, 88, 0.18);
    --done-text: #30D158;
    --done-border: rgba(48, 209, 88, 0.40);
    --crit-bg: rgba(45, 212, 191, 0.09);
    --crit-border: rgba(45, 212, 191, 0.50);
    --logo-light-display: none;
    --logo-dark-display: block;
"""

EXAM_GRID_SELECTOR = (
    '[data-testid="stVerticalBlock"]:has(.exam-grid-marker)'
    ':not(:has([data-testid="stVerticalBlock"] .exam-grid-marker))'
)

NAV_GRID_SELECTOR = (
    '[data-testid="stVerticalBlock"]:has(.nav-grid-marker)'
    ':not(:has([data-testid="stVerticalBlock"] .nav-grid-marker))'
)

THEME_GRID_SELECTOR = (
    '[data-testid="stVerticalBlock"]:has(.theme-grid-marker)'
    ':not(:has([data-testid="stVerticalBlock"] .theme-grid-marker))'
)

VARIANT_GRID_SELECTOR = (
    '[data-testid="stVerticalBlock"]:has(.variant-grid-marker)'
    ':not(:has([data-testid="stVerticalBlock"] .variant-grid-marker))'
)

COMP_CAT_GRID_SELECTOR = (
    '[data-testid="stVerticalBlock"]:has(.comp-cat-marker)'
    ':not(:has([data-testid="stVerticalBlock"] .comp-cat-marker))'
)

CALENDAR_CTA_SELECTOR = (
    '[data-testid="stVerticalBlock"]:has(.calendar-cta-marker)'
    ':not(:has([data-testid="stVerticalBlock"] .calendar-cta-marker))'
)

STORAGE_BRIDGE_SELECTOR = (
    '[data-testid="stVerticalBlock"]:has(.storage-bridge-marker)'
    ':not(:has([data-testid="stVerticalBlock"] .storage-bridge-marker))'
)

DELETE_CONFIRM_SELECTOR = (
    '[data-testid="stVerticalBlock"]:has(.delete-confirm-marker)'
    ':not(:has([data-testid="stVerticalBlock"] .delete-confirm-marker))'
)

PLAN_GRID_SELECTOR = (
    '[data-testid="stVerticalBlock"]:has(.plan-grid-marker)'
    ':not(:has([data-testid="stVerticalBlock"] .plan-grid-marker))'
)

CONFLICT_ACTIONS_SELECTOR = (
    '[data-testid="stVerticalBlock"]:has(.conflict-actions-marker)'
    ':not(:has([data-testid="stVerticalBlock"] .conflict-actions-marker))'
)

ABOUT_FOOTER_SELECTOR = (
    '[data-testid="stVerticalBlock"]:has(.about-footer-marker)'
    ':not(:has([data-testid="stVerticalBlock"] .about-footer-marker))'
)


LOCATE_ROW_SELECTOR = (
    '[data-testid="stVerticalBlock"]:has(.locate-row-marker)'
    ':not(:has([data-testid="stVerticalBlock"] .locate-row-marker))'
)

LOCATION_FIX_TILE_SELECTOR = (
    '[data-testid="stVerticalBlock"]:has(.location-fix-tile-marker)'
    ':not(:has([data-testid="stVerticalBlock"] .location-fix-tile-marker))'
)

FUNDING_FILTER_SELECTOR = (
    '[data-testid="stVerticalBlock"]:has(.funding-filter-marker)'
    ':not(:has([data-testid="stVerticalBlock"] .funding-filter-marker))'
)


def _build_exam_icon_rules() -> str:
    rules = []
    for child_idx, exam_key in enumerate(EXAMS.keys(), start=2):
        uri = get_exam_svg_data_uri(exam_key)
        rules.append(
            f""".st-key-tile_{exam_key} button::before,
.st-key-kb_tile_{exam_key} button::before,
{EXAM_GRID_SELECTOR} > div:nth-child({child_idx}) button::before {{
    background-image: url("{uri}");
}}"""
        )
    return "\n".join(rules)


def _build_variant_icon_rules(active_exam_key: str | None) -> str:
    if not active_exam_key or active_exam_key not in EXAMS:
        return ""
    rules = []
    variants = EXAMS[active_exam_key]["variants"]
    for idx, (_, v_data) in enumerate(variants.items()):
        child_idx = idx + 2
        uri = get_variant_svg_data_uri(v_data.get("icon_id", ""))
        rules.append(
            f""".st-key-varbtn_{active_exam_key}_{idx} button::before,
{VARIANT_GRID_SELECTOR} > div:nth-child({child_idx}) button::before {{
    background-image: url("{uri}");
}}"""
        )
    return "\n".join(rules)


def _build_comp_cat_icon_rules() -> str:
    rules = []
    for child_idx, (cat_key, cat_data) in enumerate(COMPARISON_CATEGORIES.items(), start=2):
        uri = get_variant_svg_data_uri(cat_data["icon_id"])
        rules.append(
            f""".st-key-compcat_{cat_key} button::before,
{COMP_CAT_GRID_SELECTOR} > div:nth-child({child_idx}) button::before {{
    background-image: url("{uri}");
}}"""
        )
    return "\n".join(rules)


def _build_plan_icon_rules(plan_exams: list[dict] | None) -> str:
    if not plan_exams:
        return ""
    rules = []
    for idx, entry in enumerate(plan_exams):
        child_idx = idx + 2
        safe_id = re.sub(r"[^a-zA-Z0-9_-]", "", str(entry.get("id", "")))
        uri = get_exam_svg_data_uri(entry.get("exam_key", ""))
        rules.append(
            f""".st-key-plan_tile_{idx}_{safe_id} button::before,
{PLAN_GRID_SELECTOR} > div:nth-child({child_idx}) button::before {{
    background-image: url("{uri}");
}}"""
        )
    return "\n".join(rules)


def get_css(
    theme_mode: str = "auto",
    active_exam_key: str | None = None,
    plan_exams: list[dict] | None = None,
) -> str:
    if theme_mode == "light":
        theme_block = f":root {{ {LIGHT_VARS} }}"
    elif theme_mode == "dark":
        theme_block = f":root {{ {DARK_VARS} }}"
    else:
        theme_block = f"""
        :root {{ {LIGHT_VARS} }}
        @media (prefers-color-scheme: dark) {{
            :root {{ {DARK_VARS} }}
        }}
        """

    icon_rules = _build_exam_icon_rules()
    variant_icon_rules = _build_variant_icon_rules(active_exam_key)
    comp_cat_icon_rules = _build_comp_cat_icon_rules()
    plan_icon_rules = _build_plan_icon_rules(plan_exams)

    return f"""
<style>
    {theme_block}

    #MainMenu, footer, header {{visibility: hidden; height: 0;}}

    .stApp {{
        background: var(--outer-bg) !important;
        color: var(--text) !important;
        font-family: -apple-system, BlinkMacSystemFont, "SF Pro Display", "Segoe UI", Roboto, sans-serif;
    }}

    /* Responsywny kontener: elegancka karta na PC, pełny ekran na telefonie */
    .block-container {{
        max-width: 980px !important;
        padding: 28px 34px 36px 34px !important;
        margin: 22px auto 32px auto !important;
        background-color: var(--bg) !important;
        border: 1px solid var(--container-border);
        border-radius: 28px;
        box-shadow: var(--container-shadow);
        font-size: 15px;
    }}

    @media (max-width: 720px) {{
        .block-container {{
            max-width: 100% !important;
            margin: 0 !important;
            padding: 14px 14px 28px 14px !important;
            border: none !important;
            border-radius: 0 !important;
            min-height: 100vh;
            box-shadow: none !important;
            font-size: 14.5px;
        }}
    }}

    /* Czytelność nagłówków i tekstów Streamlita w obu motywach */
    .stMarkdown h1, .stMarkdown h2, .stMarkdown h3,
    .stMarkdown h4, .stMarkdown h5, .stMarkdown h6,
    .stMarkdown p, .stMarkdown li {{
        color: var(--text) !important;
    }}
    .stCaption, [data-testid="stCaptionContainer"] p {{
        color: var(--text-muted) !important;
    }}

    /* Logo zawsze wyśrodkowane u góry aplikacji wraz z krótkim opisem */
    .logo-header {{
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        text-align: center;
        width: 100%;
        padding: 4px 0 10px 0;
        margin: 0 auto;
    }}
    .logo-img {{
        width: 100%;
        max-width: 310px;
        height: auto;
        object-fit: contain;
        margin: 0 auto;
    }}
    .logo-light {{
        display: var(--logo-light-display);
    }}
    .logo-dark {{
        display: var(--logo-dark-display);
    }}
    .logo-tagline {{
        max-width: 560px;
        margin: 8px auto 2px auto;
        font-size: 13.5px;
        font-weight: 500;
        line-height: 1.4;
        color: var(--text-muted);
        text-align: center;
        text-wrap: balance;
    }}
    @media (max-width: 720px) {{
        .logo-header {{
            padding: 2px 0 8px 0;
        }}
        .logo-img {{
            max-width: 230px;
        }}
        .logo-tagline {{
            max-width: 330px;
            margin: 6px auto 2px auto;
            font-size: 12.5px;
            line-height: 1.38;
        }}
    }}

    /* Pigułkowy przełącznik motywu (3 kompaktowe przyciski zamiast małych kropek) */
    {THEME_GRID_SELECTOR} {{
        display: grid !important;
        grid-template-columns: repeat(3, minmax(0, 1fr)) !important;
        gap: 6px !important;
        max-width: 340px !important;
        margin: 0 auto 10px auto !important;
        background: var(--card-bg) !important;
        border: 1px solid var(--card-border) !important;
        border-radius: 14px !important;
        padding: 4px !important;
    }}
    {THEME_GRID_SELECTOR} > div:has(.theme-grid-marker) {{
        display: none !important;
    }}
    {THEME_GRID_SELECTOR} > div {{
        width: 100% !important;
        min-width: 0 !important;
        margin: 0 !important;
    }}
    {THEME_GRID_SELECTOR} [data-testid="stButton"],
    {THEME_GRID_SELECTOR} button {{
        width: 100% !important;
        min-height: 0 !important;
    }}
    {THEME_GRID_SELECTOR} button {{
        padding: 6px 6px !important;
        border-radius: 10px !important;
        border: none !important;
        background: transparent !important;
        box-shadow: none !important;
    }}
    {THEME_GRID_SELECTOR} button p {{
        font-size: 12px !important;
        font-weight: 600 !important;
        white-space: nowrap !important;
        color: var(--text-muted) !important;
    }}
    {THEME_GRID_SELECTOR} button[kind="primary"],
    {THEME_GRID_SELECTOR} button[data-testid="stBaseButton-primary"] {{
        background: var(--bg) !important;
        border: 1px solid var(--accent) !important;
        box-shadow: var(--card-shadow) !important;
    }}
    {THEME_GRID_SELECTOR} button[kind="primary"] p,
    {THEME_GRID_SELECTOR} button[data-testid="stBaseButton-primary"] p {{
        color: var(--accent-text) !important;
    }}

    /* Górna nawigacja: Rząd 1 (Badania | Terminy | Plan) + Rząd 2 (Baza wiedzy o badaniach na całą szerokość) */
    {NAV_GRID_SELECTOR} {{
        display: grid !important;
        grid-template-columns: repeat(3, minmax(0, 1fr)) !important;
        gap: 9px !important;
        align-items: stretch !important;
    }}
    {NAV_GRID_SELECTOR} > div:has(.nav-grid-marker) {{
        display: none !important;
    }}
    {NAV_GRID_SELECTOR} > div {{
        width: 100% !important;
        min-width: 0 !important;
        margin: 0 !important;
    }}
    {NAV_GRID_SELECTOR} > div:nth-child(5),
    {NAV_GRID_SELECTOR} > div:nth-child(6),
    {NAV_GRID_SELECTOR} > div:nth-child(7),
    {NAV_GRID_SELECTOR} > div.st-key-nav_wiedza,
    {NAV_GRID_SELECTOR} > div:has(.st-key-nav_wiedza),
    {NAV_GRID_SELECTOR} > div.st-key-nav_porownania,
    {NAV_GRID_SELECTOR} > div:has(.st-key-nav_porownania),
    {NAV_GRID_SELECTOR} > div.st-key-nav_placowki,
    {NAV_GRID_SELECTOR} > div:has(.st-key-nav_placowki) {{
        grid-column: 1 / -1 !important;
    }}
    {NAV_GRID_SELECTOR} [data-testid="stButton"],
    {NAV_GRID_SELECTOR} button {{
        width: 100% !important;
        height: 100% !important;
    }}
    {NAV_GRID_SELECTOR} button {{
        padding: 11px 8px !important;
        border-radius: 14px !important;
    }}
    @media (max-width: 720px) {{
        {NAV_GRID_SELECTOR} {{
            grid-template-columns: repeat(3, minmax(0, 1fr)) !important;
            gap: 6px !important;
        }}
        {NAV_GRID_SELECTOR} button {{
            padding: 10px 4px !important;
            border-radius: 12px !important;
        }}
        {NAV_GRID_SELECTOR} button p {{
            font-size: 12.5px !important;
            white-space: nowrap !important;
        }}
    }}

    /* SIATKA KAFELKÓW BADAŃ: 4 kolumny na PC, 3 na tablecie, ZAWSZE 2 na telefonie */
    {EXAM_GRID_SELECTOR} {{
        display: grid !important;
        grid-template-columns: repeat(4, minmax(0, 1fr)) !important;
        gap: 12px !important;
        align-items: stretch !important;
    }}
    @media (max-width: 900px) {{
        {EXAM_GRID_SELECTOR} {{
            grid-template-columns: repeat(3, minmax(0, 1fr)) !important;
        }}
    }}
    @media (max-width: 720px) {{
        {EXAM_GRID_SELECTOR} {{
            grid-template-columns: repeat(2, minmax(0, 1fr)) !important;
            gap: 10px !important;
        }}
    }}
    {EXAM_GRID_SELECTOR} > div:has(.exam-grid-marker) {{
        display: none !important;
    }}
    {EXAM_GRID_SELECTOR} > div {{
        width: 100% !important;
        min-width: 0 !important;
        margin: 0 !important;
        display: flex !important;
    }}
    {EXAM_GRID_SELECTOR} [data-testid="stButton"] {{
        width: 100% !important;
        display: flex !important;
    }}
    {EXAM_GRID_SELECTOR} button {{
        width: 100% !important;
        height: 100% !important;
        min-height: 118px !important;
        display: flex !important;
        flex-direction: column !important;
        align-items: center !important;
        justify-content: center !important;
        gap: 9px !important;
        padding: 14px 10px !important;
        border-radius: 18px !important;
        text-align: center !important;
    }}
    {EXAM_GRID_SELECTOR} button::before {{
        content: "" !important;
        display: block !important;
        width: 52px !important;
        height: 52px !important;
        background-size: contain !important;
        background-repeat: no-repeat !important;
        background-position: center !important;
        flex-shrink: 0 !important;
        filter: drop-shadow(0 4px 10px rgba(0, 0, 0, 0.14));
    }}
    {EXAM_GRID_SELECTOR} button p {{
        margin: 0 !important;
        font-size: 14px !important;
        font-weight: 700 !important;
        line-height: 1.2 !important;
        text-align: center !important;
    }}
    @media (max-width: 720px) {{
        {EXAM_GRID_SELECTOR} button {{
            min-height: 106px !important;
            padding: 12px 8px !important;
            gap: 8px !important;
            border-radius: 16px !important;
        }}
        {EXAM_GRID_SELECTOR} button::before {{
            width: 48px !important;
            height: 48px !important;
        }}
        {EXAM_GRID_SELECTOR} button p {{
            font-size: 13.5px !important;
        }}
    }}

    /* Indywidualne wektorowe loga SVG dla 16 badań */
    {icon_rules}

    /* ============================================================
       SIATKA IKON OPCJI / WARIANTÓW WEWNĄTRZ SEKCJI BADANIA
       (np. Z kontrastem / Bez kontrastu, Rodzaje biopsji, Badania krwi)
       ============================================================ */
    .variant-section-label {{
        font-size: 13.5px;
        font-weight: 700;
        color: var(--text-muted);
        text-transform: uppercase;
        letter-spacing: 0.45px;
        margin: 4px 0 10px 0;
    }}
    {VARIANT_GRID_SELECTOR} {{
        display: grid !important;
        grid-template-columns: repeat(2, minmax(0, 1fr)) !important;
        gap: 12px !important;
        align-items: stretch !important;
        margin-bottom: 14px !important;
    }}
    {VARIANT_GRID_SELECTOR}:has(.variant-grid-3) {{
        grid-template-columns: repeat(3, minmax(0, 1fr)) !important;
    }}
    @media (max-width: 720px) {{
        {VARIANT_GRID_SELECTOR},
        {VARIANT_GRID_SELECTOR}:has(.variant-grid-3) {{
            grid-template-columns: repeat(2, minmax(0, 1fr)) !important;
            gap: 9px !important;
        }}
    }}
    {VARIANT_GRID_SELECTOR} > div:has(.variant-grid-marker) {{
        display: none !important;
    }}
    {VARIANT_GRID_SELECTOR} > div {{
        width: 100% !important;
        min-width: 0 !important;
        margin: 0 !important;
        display: flex !important;
    }}
    {VARIANT_GRID_SELECTOR} [data-testid="stButton"] {{
        width: 100% !important;
        display: flex !important;
    }}
    {VARIANT_GRID_SELECTOR} button {{
        width: 100% !important;
        height: 100% !important;
        min-height: 136px !important;
        display: flex !important;
        flex-direction: column !important;
        align-items: center !important;
        justify-content: flex-start !important;
        gap: 8px !important;
        padding: 15px 12px !important;
        border-radius: 18px !important;
        border: 2px solid var(--btn-border) !important;
        text-align: center !important;
    }}
    {VARIANT_GRID_SELECTOR} button::before {{
        content: "" !important;
        display: block !important;
        width: 50px !important;
        height: 50px !important;
        border-radius: 13px !important;
        background-size: contain !important;
        background-repeat: no-repeat !important;
        background-position: center !important;
        flex-shrink: 0 !important;
        filter: drop-shadow(0 4px 10px rgba(0, 0, 0, 0.16));
    }}
    {VARIANT_GRID_SELECTOR} button [data-testid="stMarkdownContainer"] {{
        width: 100% !important;
        text-align: center !important;
    }}
    {VARIANT_GRID_SELECTOR} button p {{
        margin: 0 !important;
        line-height: 1.25 !important;
        text-align: center !important;
    }}
    {VARIANT_GRID_SELECTOR} button p:first-of-type {{
        font-size: 14.5px !important;
        font-weight: 700 !important;
        color: var(--btn-text) !important;
    }}
    {VARIANT_GRID_SELECTOR} button p:last-of-type:not(:first-of-type) {{
        font-size: 12px !important;
        font-weight: 400 !important;
        color: var(--text-muted) !important;
        margin-top: 4px !important;
    }}

    /* Aktywnie wybrana opcja / wariant – wyraźne podświetlenie i kontrast */
    {VARIANT_GRID_SELECTOR} button[kind="primary"],
    {VARIANT_GRID_SELECTOR} button[data-testid="stBaseButton-primary"] {{
        background: var(--accent-grad) !important;
        border: 2px solid var(--accent) !important;
        box-shadow: 0 10px 24px rgba(15, 144, 133, 0.28) !important;
    }}
    {VARIANT_GRID_SELECTOR} button[kind="primary"]::before,
    {VARIANT_GRID_SELECTOR} button[data-testid="stBaseButton-primary"]::before {{
        outline: 2.5px solid rgba(255, 255, 255, 0.65) !important;
    }}
    {VARIANT_GRID_SELECTOR} button[kind="primary"] p:first-of-type,
    {VARIANT_GRID_SELECTOR} button[data-testid="stBaseButton-primary"] p:first-of-type {{
        color: #FFFFFF !important;
    }}
    {VARIANT_GRID_SELECTOR} button[kind="primary"] p:last-of-type:not(:first-of-type),
    {VARIANT_GRID_SELECTOR} button[data-testid="stBaseButton-primary"] p:last-of-type:not(:first-of-type) {{
        color: rgba(255, 255, 255, 0.90) !important;
    }}

    @media (max-width: 720px) {{
        {VARIANT_GRID_SELECTOR} button {{
            min-height: 126px !important;
            padding: 12px 8px !important;
            gap: 6px !important;
            border-radius: 16px !important;
        }}
        {VARIANT_GRID_SELECTOR} button::before {{
            width: 44px !important;
            height: 44px !important;
            border-radius: 12px !important;
        }}
        {VARIANT_GRID_SELECTOR} button p:first-of-type {{
            font-size: 13px !important;
        }}
        {VARIANT_GRID_SELECTOR} button p:last-of-type:not(:first-of-type) {{
            font-size: 11px !important;
        }}
    }}

    /* Indywidualne ikony SVG opcji dla bieżącej sekcji */
    {variant_icon_rules}

    /* Karta pojedynczego wariantu (gdy badanie ma 1 tryb, np. CESM, EMG) */
    .single-variant-card {{
        display: flex;
        align-items: center;
        gap: 14px;
        background: var(--accent-soft-bg);
        border: 1.5px solid var(--accent);
        border-radius: 16px;
        padding: 12px 15px;
        margin: 4px 0 14px 0;
    }}
    .single-variant-icon {{
        width: 44px;
        height: 44px;
        border-radius: 12px;
        flex-shrink: 0;
    }}
    .single-variant-title {{
        font-size: 14.5px;
        font-weight: 700;
        color: var(--text);
        line-height: 1.25;
    }}
    .single-variant-desc {{
        font-size: 12.5px;
        color: var(--text-soft);
        margin-top: 2px;
        line-height: 1.3;
    }}

    /* Nagłówek badania w widoku szczegółów + ikona w zapisanych kartach */
    .exam-title-row {{
        display: flex;
        align-items: center;
        gap: 14px;
        margin: 10px 0 14px 0;
    }}
    .exam-title-icon {{
        width: 52px;
        height: 52px;
        flex-shrink: 0;
        border-radius: 14px;
        filter: drop-shadow(0 4px 10px rgba(0, 0, 0, 0.12));
    }}
    .exam-title-text {{
        font-size: 22px;
        font-weight: 800;
        color: var(--text);
        line-height: 1.2;
        margin: 0;
    }}
    .card-exam-head {{
        display: flex;
        align-items: center;
        gap: 10px;
        min-width: 0;
    }}
    .card-exam-icon {{
        width: 34px;
        height: 34px;
        flex-shrink: 0;
        border-radius: 9px;
    }}

    /* Baner przypomnienia */
    .ios-push {{
        background: var(--push-bg);
        border: 1px solid var(--push-border);
        border-radius: 18px;
        padding: 13px 16px;
        margin: 12px 0 16px 0;
        box-shadow: var(--card-shadow);
    }}
    .ios-push-top {{
        display: flex;
        justify-content: space-between;
        font-size: 11px;
        color: var(--text-muted);
        margin-bottom: 4px;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        font-weight: 600;
    }}
    .ios-push-title {{
        font-weight: 700;
        color: var(--text);
        font-size: 14px;
    }}
    .ios-push-body {{
        color: var(--text-soft);
        font-size: 13px;
        margin-top: 3px;
        line-height: 1.4;
    }}

    /* Karty treści i responsywna siatka 2x2 na PC */
    .prep-grid {{
        display: grid;
        grid-template-columns: repeat(2, minmax(0, 1fr));
        gap: 14px;
        margin: 12px 0 6px 0;
    }}
    @media (max-width: 720px) {{
        .prep-grid {{
            grid-template-columns: 1fr;
            gap: 10px;
        }}
    }}

    .oled-card {{
        background: var(--card-bg);
        border: 1px solid var(--card-border);
        border-radius: 18px;
        padding: 16px 18px;
        margin-bottom: 12px;
        box-shadow: var(--card-shadow);
        color: var(--text);
    }}
    .prep-grid .oled-card {{
        margin-bottom: 0;
        height: 100%;
        box-sizing: border-box;
    }}
    .oled-card h4 {{
        margin: 0 0 10px 0;
        font-size: 15.5px;
        color: var(--text) !important;
    }}
    .oled-card ul {{
        margin: 0;
        padding-left: 18px;
        color: var(--text-soft);
    }}
    .oled-card li {{
        margin-bottom: 7px;
        line-height: 1.45;
        color: var(--text-soft) !important;
    }}
    .card-meta {{
        color: var(--text-muted);
        font-size: 13px;
        margin-top: 8px;
    }}
    .card-clinic {{
        color: var(--text-soft);
        font-size: 13px;
        margin-top: 4px;
    }}
    .card-notes {{
        color: var(--text-muted);
        font-size: 12.5px;
        margin-top: 4px;
    }}
    .card-progress {{
        color: var(--accent-text);
        font-size: 12.5px;
        font-weight: 600;
        margin-top: 8px;
    }}

    .badge {{
        display: inline-block;
        padding: 4px 11px;
        border-radius: 999px;
        font-size: 12px;
        font-weight: 700;
        background: var(--badge-bg);
        color: var(--badge-text);
        border: 1px solid var(--badge-border);
        white-space: nowrap;
    }}
    .badge-urgent {{
        background: var(--urgent-bg);
        color: var(--urgent-text);
        border-color: var(--urgent-border);
    }}
    .badge-done {{
        background: var(--done-bg);
        color: var(--done-text);
        border-color: var(--done-border);
    }}

    /* Ogólne przyciski */
    div.stButton > button, div.stDownloadButton > button {{
        background: var(--btn-bg) !important;
        color: var(--btn-text) !important;
        border: 1px solid var(--btn-border) !important;
        border-radius: 16px !important;
        padding: 13px 14px !important;
        font-weight: 600 !important;
        transition: all 0.18s ease;
        box-shadow: var(--card-shadow);
    }}
    div.stButton > button p, div.stDownloadButton > button p {{
        color: var(--btn-text) !important;
        font-size: 14px !important;
    }}
    div.stButton > button:hover, div.stDownloadButton > button:hover {{
        background: var(--btn-hover) !important;
        border-color: var(--accent) !important;
        color: var(--text) !important;
        transform: translateY(-1px);
    }}
    div.stButton > button[kind="primary"],
    div.stButton > button[data-testid="stBaseButton-primary"] {{
        background: var(--accent-grad) !important;
        border: none !important;
        color: #FFFFFF !important;
    }}
    div.stButton > button[kind="primary"] p,
    div.stButton > button[data-testid="stBaseButton-primary"] p {{
        color: #FFFFFF !important;
    }}

    /* Formularze, inputy, selectbox i expander */
    [data-testid="stForm"] {{
        background: var(--card-bg) !important;
        border: 1px solid var(--card-border) !important;
        border-radius: 18px !important;
        padding: 18px !important;
    }}
    .stTextInput input, .stTextArea textarea,
    .stDateInput input, .stTimeInput input {{
        background-color: var(--input-bg) !important;
        color: var(--text) !important;
        border: 1px solid var(--input-border) !important;
        border-radius: 12px !important;
    }}
    div[data-baseweb="select"] > div {{
        background-color: var(--input-bg) !important;
        color: var(--text) !important;
        border-color: var(--input-border) !important;
        border-radius: 12px !important;
    }}
    div[data-baseweb="select"] span {{
        color: var(--text) !important;
    }}
    [data-testid="stExpander"] {{
        background: var(--card-bg) !important;
        border: 1px solid var(--card-border) !important;
        border-radius: 16px !important;
        overflow: hidden;
        margin-bottom: 14px;
    }}
    [data-testid="stExpander"] summary,
    [data-testid="stExpander"] summary p {{
        color: var(--text) !important;
    }}
    label, .stCheckbox label, .stCheckbox label p {{
        color: var(--text) !important;
    }}

    .disclaimer {{
        background: var(--disclaimer-bg);
        border-left: 3px solid var(--disclaimer-border);
        border-radius: 12px;
        padding: 12px 14px;
        font-size: 12.5px;
        color: var(--disclaimer-text);
        margin: 14px 0 18px 0;
        line-height: 1.45;
    }}

    /* Oś czasu przypomnień */
    .timeline-row {{
        display: flex;
        gap: 14px;
        padding: 12px 14px;
        border-radius: 14px;
        background: var(--card-bg);
        border: 1px solid var(--card-border);
        margin-bottom: 8px;
        align-items: flex-start;
        box-shadow: var(--card-shadow);
    }}
    .timeline-row.critical {{
        border-color: var(--crit-border);
        background: var(--crit-bg);
    }}
    .timeline-day {{
        min-width: 68px;
        font-weight: 700;
        font-size: 12.5px;
        color: var(--accent-text);
    }}
    .timeline-day span {{
        color: var(--text-muted);
        font-weight: 400;
    }}
    .timeline-text {{
        font-size: 13.5px;
        color: var(--text-soft);
        line-height: 1.4;
    }}

    .nav-divider {{
        border: none;
        border-top: 1px solid var(--hr-color);
        margin: 12px 0 16px 0;
    }}
    .app-footer {{
        text-align: center;
        color: var(--text-muted);
        font-size: 12px;
        margin-top: 24px;
        padding-top: 14px;
        border-top: 1px solid var(--hr-color);
    }}

    /* Karta informacji o skierowaniu (wyświetlana wszędzie przy badaniu) */
    .referral-box {{
        border-radius: 16px;
        padding: 13px 16px;
        margin: 8px 0 14px 0;
        border: 1.5px solid var(--badge-border);
        background: var(--badge-bg);
    }}
    .referral-box.required {{
        border-color: var(--urgent-border);
        background: var(--urgent-bg);
    }}
    .referral-head {{
        display: flex;
        align-items: center;
        gap: 8px;
        font-size: 14px;
        font-weight: 800;
        color: var(--badge-text);
        margin-bottom: 4px;
    }}
    .referral-box.required .referral-head {{
        color: var(--urgent-text);
    }}
    .referral-text {{
        font-size: 13px;
        color: var(--text-soft);
        line-height: 1.45;
    }}

    /* Wyraźna ramka: za interpretację odpowiada lekarz kierujący */
    .doctor-notice {{
        background: var(--disclaimer-bg);
        border: 1.5px solid var(--disclaimer-border);
        border-left: 5px solid var(--disclaimer-border);
        border-radius: 14px;
        padding: 13px 16px;
        margin: 12px 0 16px 0;
        color: var(--disclaimer-text);
        font-size: 13px;
        line-height: 1.45;
    }}
    .doctor-notice strong {{
        display: block;
        font-size: 14px;
        margin-bottom: 4px;
        color: var(--disclaimer-text);
    }}

    /* Słowniczek radiologiczny / pojęć w wynikach */
    .glossary-grid {{
        display: grid;
        grid-template-columns: repeat(2, minmax(0, 1fr));
        gap: 10px;
        margin: 10px 0 14px 0;
    }}
    @media (max-width: 720px) {{
        .glossary-grid {{
            grid-template-columns: 1fr;
        }}
    }}
    .glossary-item {{
        background: var(--card-bg);
        border: 1px solid var(--card-border);
        border-radius: 14px;
        padding: 12px 14px;
        box-shadow: var(--card-shadow);
    }}
    .glossary-term {{
        font-size: 13.5px;
        font-weight: 700;
        color: var(--accent-text);
        margin-bottom: 4px;
    }}
    .glossary-def {{
        font-size: 12.8px;
        color: var(--text-soft);
        line-height: 1.42;
    }}

    /* Szybka tabela skierowań w Bazie Wiedzy */
    .ref-table {{
        width: 100%;
        border-collapse: collapse;
        font-size: 13px;
    }}
    .ref-table th, .ref-table td {{
        text-align: left;
        padding: 9px 10px;
        border-bottom: 1px solid var(--hr-color);
        color: var(--text-soft);
        vertical-align: top;
    }}
    .ref-table th {{
        color: var(--text);
        font-weight: 700;
        font-size: 12.5px;
        text-transform: uppercase;
        letter-spacing: 0.3px;
    }}
    .ref-pill {{
        display: inline-block;
        padding: 2px 9px;
        border-radius: 999px;
        font-size: 11.5px;
        font-weight: 700;
        background: var(--badge-bg);
        color: var(--badge-text);
    }}
    .ref-pill.req {{
        background: var(--urgent-bg);
        color: var(--urgent-text);
    }}

    /* Siatka kategorii Bazy Porównań Radiologicznych (5 na PC, 2 na telefonie) */
    {COMP_CAT_GRID_SELECTOR} {{
        display: grid !important;
        grid-template-columns: repeat(5, minmax(0, 1fr)) !important;
        gap: 10px !important;
        align-items: stretch !important;
        margin: 8px 0 14px 0 !important;
    }}
    @media (max-width: 900px) {{
        {COMP_CAT_GRID_SELECTOR} {{
            grid-template-columns: repeat(3, minmax(0, 1fr)) !important;
        }}
    }}
    @media (max-width: 720px) {{
        {COMP_CAT_GRID_SELECTOR} {{
            grid-template-columns: repeat(2, minmax(0, 1fr)) !important;
            gap: 8px !important;
        }}
    }}
    {COMP_CAT_GRID_SELECTOR} > div:has(.comp-cat-marker) {{
        display: none !important;
    }}
    {COMP_CAT_GRID_SELECTOR} > div {{
        width: 100% !important;
        min-width: 0 !important;
        margin: 0 !important;
        display: flex !important;
    }}
    {COMP_CAT_GRID_SELECTOR} [data-testid="stButton"] {{
        width: 100% !important;
        display: flex !important;
    }}
    {COMP_CAT_GRID_SELECTOR} button {{
        width: 100% !important;
        height: 100% !important;
        min-height: 112px !important;
        display: flex !important;
        flex-direction: column !important;
        align-items: center !important;
        justify-content: flex-start !important;
        gap: 7px !important;
        padding: 12px 8px !important;
        border-radius: 16px !important;
        border: 2px solid var(--btn-border) !important;
        text-align: center !important;
    }}
    {COMP_CAT_GRID_SELECTOR} button::before {{
        content: "" !important;
        display: block !important;
        width: 44px !important;
        height: 44px !important;
        border-radius: 12px !important;
        background-size: contain !important;
        background-repeat: no-repeat !important;
        background-position: center !important;
        flex-shrink: 0 !important;
        filter: drop-shadow(0 4px 10px rgba(0, 0, 0, 0.14));
    }}
    {COMP_CAT_GRID_SELECTOR} button [data-testid="stMarkdownContainer"] {{
        width: 100% !important;
        text-align: center !important;
    }}
    {COMP_CAT_GRID_SELECTOR} button p {{
        margin: 0 !important;
        line-height: 1.2 !important;
        text-align: center !important;
    }}
    {COMP_CAT_GRID_SELECTOR} button p:first-of-type {{
        font-size: 13px !important;
        font-weight: 700 !important;
        color: var(--btn-text) !important;
    }}
    {COMP_CAT_GRID_SELECTOR} button p:last-of-type:not(:first-of-type) {{
        font-size: 11px !important;
        font-weight: 400 !important;
        color: var(--text-muted) !important;
        margin-top: 3px !important;
    }}
    {COMP_CAT_GRID_SELECTOR} button[kind="primary"],
    {COMP_CAT_GRID_SELECTOR} button[data-testid="stBaseButton-primary"] {{
        background: var(--accent-grad) !important;
        border: 2px solid var(--accent) !important;
        box-shadow: 0 8px 20px rgba(15, 144, 133, 0.25) !important;
    }}
    {COMP_CAT_GRID_SELECTOR} button[kind="primary"]::before,
    {COMP_CAT_GRID_SELECTOR} button[data-testid="stBaseButton-primary"]::before {{
        outline: 2px solid rgba(255, 255, 255, 0.65) !important;
    }}
    {COMP_CAT_GRID_SELECTOR} button[kind="primary"] p:first-of-type,
    {COMP_CAT_GRID_SELECTOR} button[data-testid="stBaseButton-primary"] p:first-of-type {{
        color: #FFFFFF !important;
    }}
    {COMP_CAT_GRID_SELECTOR} button[kind="primary"] p:last-of-type:not(:first-of-type),
    {COMP_CAT_GRID_SELECTOR} button[data-testid="stBaseButton-primary"] p:last-of-type:not(:first-of-type) {{
        color: rgba(255, 255, 255, 0.88) !important;
    }}
    {comp_cat_icon_rules}

    /* Karty porównań radiologicznych */
    .comp-grid {{
        display: grid;
        grid-template-columns: repeat(2, minmax(0, 1fr));
        gap: 12px;
        margin: 12px 0 16px 0;
        align-items: stretch;
    }}
    @media (max-width: 720px) {{
        .comp-grid {{
            grid-template-columns: 1fr;
        }}
    }}
    .comp-card {{
        background: var(--card-bg);
        border: 1px solid var(--card-border);
        border-radius: 16px;
        padding: 14px 16px;
        box-shadow: var(--card-shadow);
        display: flex;
        flex-direction: column;
        gap: 8px;
        height: 100%;
        box-sizing: border-box;
    }}
    .comp-head {{
        display: flex;
        justify-content: space-between;
        align-items: flex-start;
        gap: 8px;
        flex-wrap: wrap;
    }}
    .comp-title {{
        font-size: 15px;
        font-weight: 800;
        color: var(--text);
        line-height: 1.25;
    }}
    .comp-en {{
        font-size: 11.5px;
        color: var(--text-muted);
        font-style: italic;
        margin-top: 2px;
    }}
    .comp-analogy {{
        font-size: 13px;
        color: var(--text);
        background: var(--accent-soft-bg);
        border-left: 3px solid var(--accent);
        border-radius: 8px;
        padding: 7px 10px;
        line-height: 1.4;
    }}
    .comp-meaning {{
        font-size: 13px;
        color: var(--text-soft);
        line-height: 1.45;
    }}

    /* Pasek postępu checklisty na karcie zapisanego badania */
    .progress-track {{
        width: 100%;
        height: 7px;
        background: var(--hr-color);
        border-radius: 999px;
        overflow: hidden;
        margin-top: 6px;
    }}
    .progress-fill {{
        height: 100%;
        background: var(--accent-grad);
        border-radius: 999px;
        transition: width 0.25s ease;
    }}

    /* Duży, czerwony kafelek "DODAJ DO KALENDARZA" */
    {CALENDAR_CTA_SELECTOR} {{
        gap: 0 !important;
        margin: 0 0 12px 0 !important;
    }}
    {CALENDAR_CTA_SELECTOR} > div:has(.calendar-cta-marker) {{
        display: none !important;
    }}
    {CALENDAR_CTA_SELECTOR} div.stDownloadButton > button,
    {CALENDAR_CTA_SELECTOR} [data-testid="stDownloadButton"] > button,
    div[class*="st-key-ics_"] button {{
        width: 100% !important;
        min-height: 76px !important;
        padding: 16px 18px !important;
        border-radius: 18px !important;
        background: linear-gradient(135deg, #EF4444 0%, #DC2626 55%, #B91C1C 100%) !important;
        border: 2px solid #F87171 !important;
        color: #FFFFFF !important;
        box-shadow: 0 10px 26px rgba(220, 38, 38, 0.34) !important;
        display: flex !important;
        flex-direction: column !important;
        align-items: center !important;
        justify-content: center !important;
        text-align: center !important;
        transition: all 0.18s ease !important;
    }}
    {CALENDAR_CTA_SELECTOR} div.stDownloadButton > button p,
    {CALENDAR_CTA_SELECTOR} [data-testid="stDownloadButton"] > button p,
    div[class*="st-key-ics_"] button p {{
        color: #FFFFFF !important;
        margin: 0 !important;
        line-height: 1.3 !important;
        text-align: center !important;
    }}
    {CALENDAR_CTA_SELECTOR} div.stDownloadButton > button p:first-of-type,
    {CALENDAR_CTA_SELECTOR} [data-testid="stDownloadButton"] > button p:first-of-type,
    div[class*="st-key-ics_"] button p:first-of-type {{
        font-size: 16.5px !important;
        font-weight: 800 !important;
        letter-spacing: 0.4px !important;
    }}
    {CALENDAR_CTA_SELECTOR} div.stDownloadButton > button p:last-of-type:not(:first-of-type),
    {CALENDAR_CTA_SELECTOR} [data-testid="stDownloadButton"] > button p:last-of-type:not(:first-of-type),
    div[class*="st-key-ics_"] button p:last-of-type:not(:first-of-type) {{
        font-size: 12.5px !important;
        font-weight: 500 !important;
        color: rgba(255, 255, 255, 0.92) !important;
        margin-top: 4px !important;
    }}
    {CALENDAR_CTA_SELECTOR} div.stDownloadButton > button:hover,
    {CALENDAR_CTA_SELECTOR} [data-testid="stDownloadButton"] > button:hover,
    div[class*="st-key-ics_"] button:hover {{
        background: linear-gradient(135deg, #DC2626 0%, #B91C1C 60%, #991B1B 100%) !important;
        border-color: #FCA5A5 !important;
        transform: translateY(-2px) !important;
        box-shadow: 0 14px 30px rgba(220, 38, 38, 0.45) !important;
    }}

    /* Niewidoczny mostek localStorage (nie zajmuje miejsca, ale aktywnie działa w Safari i Chrome) */
    {STORAGE_BRIDGE_SELECTOR} {{
        position: fixed !important;
        top: 0 !important;
        left: 0 !important;
        width: 1px !important;
        height: 1px !important;
        min-height: 0 !important;
        margin: 0 !important;
        padding: 0 !important;
        gap: 0 !important;
        opacity: 0 !important;
        pointer-events: none !important;
        overflow: hidden !important;
        z-index: -1 !important;
    }}

    /* Plakietka informująca o zapisie lokalnym na rozpoznanym urządzeniu */
    .device-pill {{
        display: flex;
        align-items: center;
        gap: 10px;
        background: var(--card-bg);
        border: 1px solid var(--card-border);
        border-radius: 14px;
        padding: 10px 14px;
        margin: 4px 0 14px 0;
        font-size: 12.8px;
        color: var(--text-soft);
        line-height: 1.4;
    }}
    .device-pill-icon {{
        font-size: 20px;
        line-height: 1;
        flex-shrink: 0;
    }}
    .device-pill strong {{
        color: var(--text);
    }}
    .device-pill.warn {{
        border-color: var(--urgent-border);
        background: var(--urgent-bg);
        color: var(--urgent-text);
    }}

    /* Ostrzeżenie przy usuwaniu wizyty (konieczność odwołania w placówce) */
    .cancel-alert-box {{
        background: rgba(239, 68, 68, 0.09);
        border: 2px solid #EF4444;
        border-radius: 18px;
        padding: 16px 18px;
        margin: 8px 0 10px 0;
        color: var(--text);
        line-height: 1.5;
    }}
    .cancel-alert-title {{
        font-size: 16px;
        font-weight: 800;
        color: #DC2626;
        margin-bottom: 8px;
        display: flex;
        align-items: center;
        gap: 8px;
    }}
    @media (prefers-color-scheme: dark) {{
        .cancel-alert-title {{
            color: #F87171;
        }}
    }}
    .cancel-alert-body {{
        font-size: 13.5px;
        color: var(--text);
        margin-bottom: 8px;
    }}
    .cancel-alert-highlight {{
        background: rgba(239, 68, 68, 0.14);
        border-left: 4px solid #DC2626;
        border-radius: 10px;
        padding: 10px 12px;
        font-size: 13.5px;
        font-weight: 700;
        color: var(--text);
        margin: 8px 0;
    }}
    .cancel-alert-meta {{
        font-size: 12.5px;
        color: var(--text-soft);
        margin-top: 6px;
    }}

    /* Przyciski w oknie potwierdzenia usunięcia */
    {DELETE_CONFIRM_SELECTOR} {{
        display: grid !important;
        grid-template-columns: repeat(2, minmax(0, 1fr)) !important;
        gap: 10px !important;
        margin: 0 0 14px 0 !important;
    }}
    {DELETE_CONFIRM_SELECTOR} > div:has(.delete-confirm-marker) {{
        display: none !important;
    }}
    {DELETE_CONFIRM_SELECTOR} > div {{
        width: 100% !important;
        min-width: 0 !important;
        margin: 0 !important;
    }}
    div[class*="st-key-confirm_del_yes_"] button {{
        background: linear-gradient(135deg, #EF4444 0%, #DC2626 100%) !important;
        border: none !important;
        color: #FFFFFF !important;
    }}
    div[class*="st-key-confirm_del_yes_"] button p {{
        color: #FFFFFF !important;
        font-weight: 700 !important;
    }}
    div[class*="st-key-del_"] button {{
        border-color: rgba(239, 68, 68, 0.45) !important;
        color: #DC2626 !important;
    }}
    div[class*="st-key-del_"] button p {{
        color: #DC2626 !important;
        font-weight: 700 !important;
    }}
    @media (prefers-color-scheme: dark) {{
        div[class*="st-key-del_"] button p {{
            color: #F87171 !important;
        }}
    }}

    /* Baner po usunięciu wizyty */
    .deleted-toast-box {{
        background: var(--urgent-bg);
        border: 1.5px solid var(--urgent-border);
        border-radius: 16px;
        padding: 13px 16px;
        margin: 0 0 14px 0;
        color: var(--text);
        font-size: 13.5px;
        line-height: 1.45;
    }}

    /* Wygląd okna dialogowego (popup) w obu motywach */
    [data-testid="stDialog"] [role="dialog"] {{
        background-color: var(--bg) !important;
        color: var(--text) !important;
        border: 1.5px solid var(--container-border) !important;
        border-radius: 22px !important;
    }}
    [data-testid="stDialog"] [role="dialog"] h1,
    [data-testid="stDialog"] [role="dialog"] h2,
    [data-testid="stDialog"] [role="dialog"] h3,
    [data-testid="stDialog"] [role="dialog"] p,
    [data-testid="stDialog"] [role="dialog"] span {{
        color: var(--text) !important;
    }}
    [data-testid="stDialog"] button[aria-label="Close"] svg {{
        fill: var(--text) !important;
        color: var(--text) !important;
    }}

    /* ============================================================
       SIATKA IKON ZAPISANYCH BADAŃ W ZAKŁADCE PLAN
       ============================================================ */
    {PLAN_GRID_SELECTOR} {{
        display: grid !important;
        grid-template-columns: repeat(4, minmax(0, 1fr)) !important;
        gap: 10px !important;
        align-items: stretch !important;
        margin: 4px 0 14px 0 !important;
    }}
    {PLAN_GRID_SELECTOR}:has(.plan-grid-1) {{
        grid-template-columns: minmax(0, 260px) !important;
    }}
    {PLAN_GRID_SELECTOR}:has(.plan-grid-2) {{
        grid-template-columns: repeat(2, minmax(0, 1fr)) !important;
    }}
    {PLAN_GRID_SELECTOR}:has(.plan-grid-3) {{
        grid-template-columns: repeat(3, minmax(0, 1fr)) !important;
    }}
    @media (max-width: 900px) {{
        {PLAN_GRID_SELECTOR} {{
            grid-template-columns: repeat(3, minmax(0, 1fr)) !important;
        }}
        {PLAN_GRID_SELECTOR}:has(.plan-grid-1) {{
            grid-template-columns: minmax(0, 260px) !important;
        }}
        {PLAN_GRID_SELECTOR}:has(.plan-grid-2) {{
            grid-template-columns: repeat(2, minmax(0, 1fr)) !important;
        }}
    }}
    @media (max-width: 720px) {{
        {PLAN_GRID_SELECTOR},
        {PLAN_GRID_SELECTOR}:has(.plan-grid-2),
        {PLAN_GRID_SELECTOR}:has(.plan-grid-3) {{
            grid-template-columns: repeat(2, minmax(0, 1fr)) !important;
            gap: 8px !important;
        }}
        {PLAN_GRID_SELECTOR}:has(.plan-grid-1) {{
            grid-template-columns: 1fr !important;
        }}
    }}
    {PLAN_GRID_SELECTOR} > div:has(.plan-grid-marker) {{
        display: none !important;
    }}
    {PLAN_GRID_SELECTOR} > div {{
        width: 100% !important;
        min-width: 0 !important;
        margin: 0 !important;
        display: flex !important;
    }}
    {PLAN_GRID_SELECTOR} [data-testid="stButton"] {{
        width: 100% !important;
        display: flex !important;
    }}
    {PLAN_GRID_SELECTOR} button {{
        width: 100% !important;
        height: 100% !important;
        min-height: 122px !important;
        display: flex !important;
        flex-direction: column !important;
        align-items: center !important;
        justify-content: flex-start !important;
        gap: 7px !important;
        padding: 13px 10px !important;
        border-radius: 18px !important;
        border: 2px solid var(--btn-border) !important;
        text-align: center !important;
    }}
    {PLAN_GRID_SELECTOR} button::before {{
        content: "" !important;
        display: block !important;
        width: 48px !important;
        height: 48px !important;
        border-radius: 13px !important;
        background-size: contain !important;
        background-repeat: no-repeat !important;
        background-position: center !important;
        flex-shrink: 0 !important;
        filter: drop-shadow(0 4px 10px rgba(0, 0, 0, 0.16));
    }}
    {PLAN_GRID_SELECTOR} button [data-testid="stMarkdownContainer"] {{
        width: 100% !important;
        text-align: center !important;
    }}
    {PLAN_GRID_SELECTOR} button p {{
        margin: 0 !important;
        line-height: 1.25 !important;
        text-align: center !important;
    }}
    {PLAN_GRID_SELECTOR} button p:first-of-type {{
        font-size: 14px !important;
        font-weight: 700 !important;
        color: var(--btn-text) !important;
    }}
    {PLAN_GRID_SELECTOR} button p:last-of-type:not(:first-of-type) {{
        font-size: 12px !important;
        font-weight: 600 !important;
        color: var(--accent-text) !important;
        margin-top: 4px !important;
    }}
    {PLAN_GRID_SELECTOR} button[kind="primary"],
    {PLAN_GRID_SELECTOR} button[data-testid="stBaseButton-primary"] {{
        background: var(--accent-grad) !important;
        border: 2px solid var(--accent) !important;
        box-shadow: 0 10px 24px rgba(15, 144, 133, 0.28) !important;
    }}
    {PLAN_GRID_SELECTOR} button[kind="primary"]::before,
    {PLAN_GRID_SELECTOR} button[data-testid="stBaseButton-primary"]::before {{
        outline: 2.5px solid rgba(255, 255, 255, 0.65) !important;
    }}
    {PLAN_GRID_SELECTOR} button[kind="primary"] p:first-of-type,
    {PLAN_GRID_SELECTOR} button[data-testid="stBaseButton-primary"] p:first-of-type {{
        color: #FFFFFF !important;
    }}
    {PLAN_GRID_SELECTOR} button[kind="primary"] p:last-of-type:not(:first-of-type),
    {PLAN_GRID_SELECTOR} button[data-testid="stBaseButton-primary"] p:last-of-type:not(:first-of-type) {{
        color: rgba(255, 255, 255, 0.94) !important;
    }}
    @media (max-width: 720px) {{
        {PLAN_GRID_SELECTOR} button {{
            min-height: 112px !important;
            padding: 11px 7px !important;
            gap: 6px !important;
            border-radius: 16px !important;
        }}
        {PLAN_GRID_SELECTOR} button::before {{
            width: 42px !important;
            height: 42px !important;
            border-radius: 11px !important;
        }}
        {PLAN_GRID_SELECTOR} button p:first-of-type {{
            font-size: 13px !important;
        }}
        {PLAN_GRID_SELECTOR} button p:last-of-type:not(:first-of-type) {{
            font-size: 11.2px !important;
        }}
    }}

    /* Indywidualne ikony SVG dla zapisanych badań w zakładce Plan */
    {plan_icon_rules}

    /* Karta podsumowania wybranego badania nad osią przypomnień */
    .plan-selected-bar {{
        display: flex;
        align-items: center;
        gap: 12px;
        background: var(--card-bg);
        border: 1.5px solid var(--badge-border);
        border-radius: 16px;
        padding: 12px 15px;
        margin: 0 0 14px 0;
        box-shadow: var(--card-shadow);
    }}
    .plan-selected-title {{
        font-size: 14.5px;
        font-weight: 800;
        color: var(--text);
        line-height: 1.25;
    }}
    .plan-selected-meta {{
        font-size: 12.5px;
        color: var(--text-muted);
        margin-top: 3px;
        line-height: 1.35;
    }}

    /* ============================================================
       OSTRZEŻENIA O KOLIZJACH TERMINÓW I KONTRAŚCIE
       ============================================================ */
    .conflict-day-box {{
        background: var(--card-bg);
        border: 1px solid var(--card-border);
        border-radius: 14px;
        padding: 11px 14px;
        margin: 0 0 10px 0;
        font-size: 13px;
        color: var(--text-soft);
    }}
    .conflict-day-title {{
        font-size: 12px;
        font-weight: 800;
        text-transform: uppercase;
        letter-spacing: 0.4px;
        color: var(--text-muted);
        margin-bottom: 6px;
    }}
    .conflict-day-item {{
        display: flex;
        justify-content: space-between;
        align-items: center;
        gap: 8px;
        padding: 5px 0;
        border-top: 1px solid var(--hr-color);
        flex-wrap: wrap;
    }}
    .conflict-day-item:first-of-type {{
        border-top: none;
        padding-top: 2px;
    }}
    .conflict-day-item strong {{
        color: var(--text);
    }}
    .conflict-card {{
        border-radius: 15px;
        padding: 12px 14px;
        margin: 0 0 10px 0;
        line-height: 1.45;
    }}
    .conflict-card.high {{
        background: rgba(239, 68, 68, 0.10);
        border: 1.5px solid #EF4444;
        border-left: 5px solid #DC2626;
    }}
    .conflict-card.medium {{
        background: var(--urgent-bg);
        border: 1.5px solid var(--urgent-border);
        border-left: 5px solid #F59E0B;
    }}
    .conflict-card-title {{
        font-size: 14px;
        font-weight: 800;
        margin-bottom: 5px;
        color: var(--text);
    }}
    .conflict-card.high .conflict-card-title {{
        color: #DC2626;
    }}
    @media (prefers-color-scheme: dark) {{
        .conflict-card.high .conflict-card-title {{
            color: #F87171;
        }}
    }}
    .conflict-card-reason {{
        font-size: 13px;
        color: var(--text-soft);
    }}
    .conflict-card-sug {{
        font-size: 12.6px;
        font-weight: 700;
        color: var(--text);
        margin-top: 6px;
        padding-top: 6px;
        border-top: 1px dashed var(--hr-color);
    }}
    .conflict-question {{
        font-size: 13.5px;
        font-weight: 700;
        color: var(--text);
        margin: 10px 0 8px 0;
        text-align: center;
    }}
    {CONFLICT_ACTIONS_SELECTOR} {{
        display: flex !important;
        flex-direction: column !important;
        gap: 8px !important;
        margin: 4px 0 4px 0 !important;
    }}
    {CONFLICT_ACTIONS_SELECTOR} > div:has(.conflict-actions-marker) {{
        display: none !important;
    }}
    div[class*="st-key-conflict_force_save"] button {{
        border-color: rgba(239, 68, 68, 0.5) !important;
    }}
    div[class*="st-key-conflict_force_save"] button p {{
        color: #DC2626 !important;
        font-weight: 700 !important;
    }}
    @media (prefers-color-scheme: dark) {{
        div[class*="st-key-conflict_force_save"] button p {{
            color: #F87171 !important;
        }}
    }}

    /* Zwarty pasek ostrzeżenia na karcie zapisanego terminu (gdy pacjent zapisał mimo kolizji) */
    .card-conflict-note {{
        margin-top: 8px;
        padding: 8px 11px;
        border-radius: 10px;
        font-size: 12.2px;
        line-height: 1.4;
        background: var(--urgent-bg);
        border: 1px solid var(--urgent-border);
        color: var(--urgent-text);
    }}
    .card-conflict-note.high {{
        background: rgba(239, 68, 68, 0.11);
        border-color: rgba(239, 68, 68, 0.45);
        color: #DC2626;
    }}
    @media (prefers-color-scheme: dark) {{
        .card-conflict-note.high {{
            color: #F87171;
        }}
    }}

    /* Malutkie, dyskretne przyciski "O aplikacji" i "O autorze" obok siebie na samym dole */
    {ABOUT_FOOTER_SELECTOR} {{
        display: flex !important;
        flex-direction: row !important;
        flex-wrap: wrap !important;
        justify-content: center !important;
        align-items: center !important;
        width: 100% !important;
        margin: 8px 0 0 0 !important;
        padding: 0 !important;
        gap: 8px !important;
    }}
    {ABOUT_FOOTER_SELECTOR} > div:has(.about-footer-marker) {{
        display: none !important;
    }}
    {ABOUT_FOOTER_SELECTOR} > div,
    {ABOUT_FOOTER_SELECTOR} [data-testid="stButton"] {{
        width: auto !important;
        margin: 0 !important;
    }}
    {ABOUT_FOOTER_SELECTOR} button,
    .st-key-about_app_btn button,
    .st-key-about_author_btn button,
    .st-key-about_legal_btn button {{
        width: auto !important;
        min-height: 0 !important;
        padding: 4px 12px !important;
        border-radius: 999px !important;
        background: transparent !important;
        border: 1px solid var(--card-border) !important;
        box-shadow: none !important;
        line-height: 1.2 !important;
    }}
    {ABOUT_FOOTER_SELECTOR} button p,
    .st-key-about_app_btn button p,
    .st-key-about_author_btn button p,
    .st-key-about_legal_btn button p {{
        font-size: 11.5px !important;
        font-weight: 600 !important;
        color: var(--text-muted) !important;
        margin: 0 !important;
        white-space: nowrap !important;
    }}
    {ABOUT_FOOTER_SELECTOR} button:hover,
    .st-key-about_app_btn button:hover,
    .st-key-about_author_btn button:hover,
    .st-key-about_legal_btn button:hover {{
        background: var(--card-bg) !important;
        border-color: var(--accent) !important;
        transform: none !important;
    }}
    {ABOUT_FOOTER_SELECTOR} button:hover p,
    .st-key-about_app_btn button:hover p,
    .st-key-about_author_btn button:hover p,
    .st-key-about_legal_btn button:hover p {{
        color: var(--accent-text) !important;
    }}

    /* Sekcje wewnątrz okna "O aplikacji • O autorze" */
    .about-card {{
        background: var(--card-bg);
        border: 1px solid var(--card-border);
        border-radius: 15px;
        padding: 13px 15px;
        margin: 0 0 10px 0;
        color: var(--text-soft);
        font-size: 13.3px;
        line-height: 1.5;
    }}
    .about-card h4 {{
        margin: 0 0 6px 0;
        font-size: 14.5px;
        font-weight: 800;
        color: var(--text) !important;
    }}
    .about-card p {{
        margin: 0;
        color: var(--text-soft) !important;
    }}
    .about-card ul {{
        margin: 4px 0 0 0;
        padding-left: 18px;
    }}
    .about-card li {{
        margin-bottom: 6px;
        color: var(--text-soft) !important;
    }}
    .about-card li:last-child {{
        margin-bottom: 0;
    }}
    .about-card strong {{
        color: var(--text);
    }}
    .about-privacy {{
        background: var(--badge-bg);
        border: 1px solid var(--badge-border);
        border-radius: 15px;
        padding: 12px 15px;
        margin: 0 0 10px 0;
        font-size: 13.2px;
        line-height: 1.48;
        color: var(--text-soft);
    }}
    .about-privacy strong.about-sec-head {{
        display: block;
        font-size: 14px;
        font-weight: 800;
        color: var(--accent-text);
        margin-bottom: 4px;
    }}
    .about-note {{
        background: var(--disclaimer-bg);
        border: 1px solid var(--disclaimer-border);
        border-left: 4px solid var(--disclaimer-border);
        border-radius: 14px;
        padding: 12px 15px;
        margin: 0 0 4px 0;
        font-size: 13px;
        line-height: 1.48;
        color: var(--disclaimer-text);
    }}
    .about-note strong.about-sec-head {{
        display: block;
        font-size: 14px;
        font-weight: 800;
        color: var(--disclaimer-text);
        margin-bottom: 4px;
    }}

    /* ============================================================
       WYSZUKIWARKA PLACÓWEK ("GDZIE WYKONAĆ BADANIE")
       ============================================================ */
    .facility-card {{
        background: var(--card-bg);
        border: 1px solid var(--card-border);
        border-radius: 18px;
        padding: 15px 17px;
        margin: 0 0 10px 0;
        box-shadow: var(--card-shadow);
    }}
    .facility-card.rco {{
        border-color: var(--accent);
        border-left: 4px solid var(--accent);
    }}
    .facility-head {{
        display: flex;
        justify-content: space-between;
        align-items: flex-start;
        gap: 10px;
        flex-wrap: wrap;
        margin-bottom: 6px;
    }}
    .facility-name {{
        font-size: 15.5px;
        font-weight: 800;
        color: var(--text);
        line-height: 1.3;
    }}
    .facility-meta {{
        font-size: 13px;
        color: var(--text-soft);
        line-height: 1.48;
        margin-top: 3px;
    }}
    .facility-meta a {{
        color: var(--accent-text);
        font-weight: 700;
        text-decoration: none;
    }}
    .facility-meta a:hover {{
        text-decoration: underline;
    }}
    .facility-note {{
        font-size: 12.5px;
        color: var(--text-muted);
        line-height: 1.42;
        margin-top: 6px;
    }}
    .facility-tags {{
        display: flex;
        flex-wrap: wrap;
        gap: 6px;
        margin-top: 9px;
    }}
    .facility-tag {{
        display: inline-block;
        padding: 3px 9px;
        border-radius: 999px;
        font-size: 11.5px;
        font-weight: 700;
        background: var(--badge-bg);
        color: var(--badge-text);
        border: 1px solid var(--badge-border);
    }}
    .facility-links {{
        display: flex;
        flex-wrap: wrap;
        gap: 8px;
        margin-top: 11px;
    }}
    .facility-link-btn {{
        display: inline-flex;
        align-items: center;
        gap: 6px;
        padding: 8px 14px;
        border-radius: 12px;
        background: var(--accent-grad);
        color: #FFFFFF !important;
        text-decoration: none !important;
        font-size: 13px;
        font-weight: 700;
        box-shadow: 0 4px 12px rgba(15, 144, 133, 0.22);
        transition: transform 0.15s ease, opacity 0.15s ease;
    }}
    .facility-link-btn:hover {{
        opacity: 0.94;
        transform: translateY(-1px);
    }}
    .facility-link-btn.secondary {{
        background: var(--btn-bg);
        color: var(--btn-text) !important;
        border: 1px solid var(--btn-border);
        box-shadow: none;
    }}
    .facility-link-btn.secondary:hover {{
        border-color: var(--accent);
        background: var(--btn-hover);
    }}
    .facility-cities-hint {{
        font-size: 12.5px;
        color: var(--text-muted);
        line-height: 1.45;
        margin: 4px 0 10px 0;
    }}
    .facility-cities-hint strong {{
        color: var(--text-soft);
    }}

    .nearest-subhead {{
        font-size: 13px;
        font-weight: 700;
        color: var(--text-muted);
        text-transform: uppercase;
        letter-spacing: 0.35px;
        margin: 14px 0 8px 0;
    }}
    .dist-badge {{
        display: inline-block;
        padding: 3px 10px;
        border-radius: 999px;
        font-size: 11.5px;
        font-weight: 800;
        background: var(--urgent-bg);
        color: var(--urgent-text);
        border: 1px solid var(--urgent-border);
        white-space: nowrap;
    }}

    /* Kompaktowy wiersz przycisku "🔄 Odśwież lokalizację" */
    {LOCATE_ROW_SELECTOR} {{
        display: flex !important;
        flex-direction: row !important;
        flex-wrap: wrap !important;
        align-items: center !important;
        gap: 8px !important;
        margin: 4px 0 10px 0 !important;
    }}
    {LOCATE_ROW_SELECTOR} > div:has(.locate-row-marker) {{
        display: none !important;
    }}
    {LOCATE_ROW_SELECTOR} > div,
    {LOCATE_ROW_SELECTOR} [data-testid="stButton"] {{
        width: auto !important;
        margin: 0 !important;
    }}
    {LOCATE_ROW_SELECTOR} button {{
        width: auto !important;
        min-height: 0 !important;
        padding: 7px 13px !important;
        border-radius: 12px !important;
        background: var(--card-bg) !important;
        border: 1.5px solid var(--badge-border) !important;
        box-shadow: none !important;
    }}
    {LOCATE_ROW_SELECTOR} button p {{
        font-size: 12.5px !important;
        font-weight: 700 !important;
        color: var(--accent-text) !important;
        margin: 0 !important;
        white-space: nowrap !important;
    }}
    {LOCATE_ROW_SELECTOR} button:hover {{
        background: var(--btn-hover) !important;
        border-color: var(--accent) !important;
    }}
    .geo-status-pill {{
        background: var(--card-bg);
        border: 1px dashed var(--badge-border);
        border-radius: 13px;
        padding: 9px 13px;
        margin: 0 0 10px 0;
        font-size: 12.8px;
        color: var(--text-soft);
        line-height: 1.42;
    }}
    .geo-status-pill.warn {{
        background: var(--urgent-bg);
        border-color: var(--urgent-border);
        color: var(--urgent-text);
    }}
    .geo-banner {{
        background: var(--badge-bg);
        border: 1.5px solid var(--badge-border);
        border-left: 5px solid var(--accent);
        border-radius: 15px;
        padding: 12px 15px;
        margin: 4px 0 11px 0;
        font-size: 13.1px;
        line-height: 1.46;
        color: var(--text-soft);
    }}
    .geo-banner strong {{
        color: var(--text);
    }}
    .geo-banner .geo-head {{
        font-size: 13.8px;
        font-weight: 800;
        color: var(--accent-text);
        margin-bottom: 3px;
    }}
    .geo-banner.approx {{
        border-left-color: #F59E0B;
    }}

    /* Kompaktowy kafelek "Błędna lokalizacja? Kliknij" otwierający okno korekty */
    {LOCATION_FIX_TILE_SELECTOR} {{
        display: flex !important;
        flex-direction: row !important;
        flex-wrap: wrap !important;
        align-items: center !important;
        gap: 8px !important;
        margin: -2px 0 12px 0 !important;
    }}
    {LOCATION_FIX_TILE_SELECTOR} > div:has(.location-fix-tile-marker) {{
        display: none !important;
    }}
    {LOCATION_FIX_TILE_SELECTOR} > div,
    {LOCATION_FIX_TILE_SELECTOR} [data-testid="stButton"] {{
        width: auto !important;
        margin: 0 !important;
    }}
    {LOCATION_FIX_TILE_SELECTOR} button {{
        width: auto !important;
        min-height: 0 !important;
        padding: 7px 14px !important;
        border-radius: 12px !important;
        background: var(--card-bg) !important;
        border: 1.5px dashed var(--accent) !important;
        box-shadow: 0 2px 8px rgba(15, 144, 133, 0.08) !important;
    }}
    {LOCATION_FIX_TILE_SELECTOR} button p {{
        font-size: 12.6px !important;
        font-weight: 700 !important;
        color: var(--accent-text) !important;
        margin: 0 !important;
        white-space: nowrap !important;
    }}
    {LOCATION_FIX_TILE_SELECTOR} button:hover {{
        background: var(--accent-soft-bg) !important;
        border-style: solid !important;
        border-color: var(--accent) !important;
    }}
    @media (max-width: 720px) {{
        {LOCATION_FIX_TILE_SELECTOR} button {{
            padding: 7px 12px !important;
        }}
        {LOCATION_FIX_TILE_SELECTOR} button p {{
            font-size: 12px !important;
            white-space: normal !important;
        }}
    }}
    .loc-modal-desc {{
        font-size: 13.5px;
        color: var(--text-soft);
        line-height: 1.48;
        margin: 0 0 12px 0;
    }}
    .geo-banner.manual {{
        border-left-color: var(--accent);
        background: var(--accent-soft-bg);
    }}

    /* Kompaktowy filtr: Wszystkie | Badania NFZ | Badania komercyjne */
    {FUNDING_FILTER_SELECTOR} {{
        display: grid !important;
        grid-template-columns: repeat(3, minmax(0, 1fr)) !important;
        gap: 7px !important;
        margin: 4px 0 12px 0 !important;
    }}
    {FUNDING_FILTER_SELECTOR} > div:has(.funding-filter-marker) {{
        display: none !important;
    }}
    {FUNDING_FILTER_SELECTOR} > div,
    {FUNDING_FILTER_SELECTOR} [data-testid="stButton"] {{
        width: 100% !important;
        margin: 0 !important;
    }}
    {FUNDING_FILTER_SELECTOR} button {{
        padding: 8px 8px !important;
        border-radius: 12px !important;
        min-height: 0 !important;
    }}
    {FUNDING_FILTER_SELECTOR} button p {{
        font-size: 12.5px !important;
        font-weight: 700 !important;
        white-space: nowrap !important;
    }}
    .funding-note {{
        font-size: 12.4px;
        color: var(--text-muted);
        margin: -4px 0 12px 0;
        line-height: 1.4;
    }}
</style>
"""
