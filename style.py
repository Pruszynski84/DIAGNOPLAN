LIGHT_VARS = """
    color-scheme: light;
    --outer-bg: radial-gradient(circle at top, #E9EFF8 0%, #DCE3EE 65%, #D0D8E5 100%);
    --bg: #F2F2F7;
    --frame-border: #CBD5E1;
    --frame-shadow: 0 24px 64px rgba(15, 23, 42, 0.16), inset 0 0 0 1px rgba(255, 255, 255, 0.7);
    --card-bg: #FFFFFF;
    --card-border: #E2E8F0;
    --card-shadow: 0 2px 10px rgba(15, 23, 42, 0.04);
    --btn-bg: #FFFFFF;
    --btn-border: #D5DCE6;
    --btn-hover: #EFF6FF;
    --btn-text: #0F172A;
    --text: #111827;
    --text-muted: #64748B;
    --text-soft: #334155;
    --title-grad: linear-gradient(90deg, #0F172A 0%, #007AFF 100%);
    --accent: #007AFF;
    --accent-grad: linear-gradient(135deg, #007AFF, #0056CC);
    --accent-text: #0066CC;
    --push-bg: rgba(255, 255, 255, 0.96);
    --push-border: #DCE4F0;
    --input-bg: #FFFFFF;
    --input-border: #CBD5E1;
    --disclaimer-bg: #FFFBEB;
    --disclaimer-text: #92400E;
    --disclaimer-border: #F59E0B;
    --hr-color: #E2E8F0;
    --home-bar: #CBD5E1;
    --badge-bg: rgba(0, 122, 255, 0.12);
    --badge-text: #0066CC;
    --badge-border: rgba(0, 122, 255, 0.28);
    --urgent-bg: rgba(245, 158, 11, 0.15);
    --urgent-text: #B45309;
    --urgent-border: rgba(245, 158, 11, 0.35);
    --done-bg: rgba(16, 185, 129, 0.14);
    --done-text: #047857;
    --done-border: rgba(16, 185, 129, 0.35);
    --crit-bg: rgba(0, 122, 255, 0.08);
    --crit-border: rgba(0, 122, 255, 0.45);
    --pill-bg: #E5E7EB;
"""

DARK_VARS = """
    color-scheme: dark;
    --outer-bg: radial-gradient(circle at top, #131a29 0%, #050608 65%, #000000 100%);
    --bg: #000000;
    --frame-border: #23262F;
    --frame-shadow: 0 28px 80px rgba(0, 0, 0, 0.85), inset 0 0 0 1px rgba(255, 255, 255, 0.08);
    --card-bg: #111318;
    --card-border: #1F2430;
    --card-shadow: none;
    --btn-bg: #141720;
    --btn-border: #252A38;
    --btn-hover: #1B2130;
    --btn-text: #F9FAFB;
    --text: #F5F7FA;
    --text-muted: #9CA3AF;
    --text-soft: #D1D5DB;
    --title-grad: linear-gradient(90deg, #FFFFFF 0%, #60A5FA 100%);
    --accent: #0A84FF;
    --accent-grad: linear-gradient(135deg, #0A84FF, #0060DF);
    --accent-text: #60A5FA;
    --push-bg: rgba(28, 31, 40, 0.94);
    --push-border: rgba(255, 255, 255, 0.12);
    --input-bg: #141720;
    --input-border: #262C3B;
    --disclaimer-bg: rgba(255, 159, 10, 0.09);
    --disclaimer-text: #E5C99B;
    --disclaimer-border: #FF9F0A;
    --hr-color: #1F2430;
    --home-bar: #3A3F4B;
    --badge-bg: rgba(10, 132, 255, 0.18);
    --badge-text: #5AC8FA;
    --badge-border: rgba(10, 132, 255, 0.35);
    --urgent-bg: rgba(255, 159, 10, 0.18);
    --urgent-text: #FFB340;
    --urgent-border: rgba(255, 159, 10, 0.40);
    --done-bg: rgba(48, 209, 88, 0.18);
    --done-text: #30D158;
    --done-border: rgba(48, 209, 88, 0.40);
    --crit-bg: rgba(10, 132, 255, 0.10);
    --crit-border: rgba(10, 132, 255, 0.55);
    --pill-bg: #141720;
"""


def get_css(theme_mode: str = "auto") -> str:
    if theme_mode == "light":
        theme_block = f":root {{ {LIGHT_VARS} }}"
    elif theme_mode == "dark":
        theme_block = f":root {{ {DARK_VARS} }}"
    else:
        # Domyślnie zgodny z motywem systemu / telefonu
        theme_block = f"""
        :root {{ {LIGHT_VARS} }}
        @media (prefers-color-scheme: dark) {{
            :root {{ {DARK_VARS} }}
        }}
        """

    return f"""
<style>
    {theme_block}

    #MainMenu, footer, header {{visibility: hidden; height: 0;}}

    .stApp {{
        background: var(--outer-bg) !important;
        color: var(--text) !important;
        font-family: -apple-system, BlinkMacSystemFont, "SF Pro Display", "Segoe UI", Roboto, sans-serif;
    }}

    /* Ramka telefonu na ekranie komputera */
    .block-container {{
        max-width: 430px !important;
        padding: 18px 18px 28px 18px !important;
        margin: 18px auto !important;
        background-color: var(--bg) !important;
        border: 7px solid var(--frame-border);
        border-radius: 48px;
        box-shadow: var(--frame-shadow);
        min-height: 820px;
        font-size: 14.5px;
    }}

    /* Pełny ekran na telefonie */
    @media (max-width: 500px) {{
        .block-container {{
            max-width: 100% !important;
            margin: 0 !important;
            padding: 14px 16px 28px 16px !important;
            border: none !important;
            border-radius: 0 !important;
            min-height: 100vh;
            box-shadow: none !important;
        }}
    }}

    /* Globalna czytelność nagłówków i tekstów Streamlita w obu motywach */
    .stMarkdown h1, .stMarkdown h2, .stMarkdown h3,
    .stMarkdown h4, .stMarkdown h5, .stMarkdown h6,
    .stMarkdown p, .stMarkdown li {{
        color: var(--text) !important;
    }}
    .stCaption, [data-testid="stCaptionContainer"] p {{
        color: var(--text-muted) !important;
    }}

    .app-brand {{
        margin: 0 0 10px 0;
    }}
    .app-title {{
        font-size: 26px;
        font-weight: 800;
        letter-spacing: 0.4px;
        background: var(--title-grad);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 0;
        line-height: 1.15;
    }}
    .app-sub {{
        font-size: 12.5px;
        color: var(--text-muted);
        margin-top: 3px;
        letter-spacing: 0.3px;
    }}

    /* Pasek wyboru motywu (kompaktowy na jednej linii) */
    .theme-wrap {{
        margin: 0 0 6px 0;
    }}
    div[data-testid="stRadio"] > div[role="radiogroup"] {{
        gap: 6px;
    }}
    div[data-testid="stRadio"] label {{
        color: var(--text) !important;
    }}
    div[data-testid="stRadio"] label p {{
        color: var(--text) !important;
        font-size: 13px !important;
    }}

    .ios-push {{
        background: var(--push-bg);
        border: 1px solid var(--push-border);
        border-radius: 20px;
        padding: 12px 14px;
        margin-bottom: 14px;
        backdrop-filter: blur(12px);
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
    }}
    .ios-push-title {{
        font-weight: 700;
        color: var(--text);
        font-size: 13.5px;
    }}
    .ios-push-body {{
        color: var(--text-soft);
        font-size: 12.5px;
        margin-top: 2px;
        line-height: 1.35;
    }}

    .oled-card {{
        background: var(--card-bg);
        border: 1px solid var(--card-border);
        border-radius: 18px;
        padding: 14px 16px;
        margin-bottom: 12px;
        box-shadow: var(--card-shadow);
        color: var(--text);
    }}
    .oled-card h4 {{
        margin: 0 0 8px 0;
        font-size: 15px;
        color: var(--text) !important;
    }}
    .oled-card ul {{
        margin: 0;
        padding-left: 18px;
        color: var(--text-soft);
    }}
    .oled-card li {{
        margin-bottom: 6px;
        line-height: 1.4;
        color: var(--text-soft) !important;
    }}
    .card-meta {{
        color: var(--text-muted);
        font-size: 13px;
        margin-top: 6px;
    }}
    .card-clinic {{
        color: var(--text-soft);
        font-size: 12.5px;
        margin-top: 4px;
    }}
    .card-notes {{
        color: var(--text-muted);
        font-size: 12px;
        margin-top: 4px;
    }}
    .card-progress {{
        color: var(--accent-text);
        font-size: 12px;
        font-weight: 600;
        margin-top: 8px;
    }}

    .badge {{
        display: inline-block;
        padding: 3px 10px;
        border-radius: 999px;
        font-size: 11.5px;
        font-weight: 700;
        background: var(--badge-bg);
        color: var(--badge-text);
        border: 1px solid var(--badge-border);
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

    div.stButton > button, div.stDownloadButton > button {{
        background: var(--btn-bg) !important;
        color: var(--btn-text) !important;
        border: 1px solid var(--btn-border) !important;
        border-radius: 18px !important;
        padding: 14px 12px !important;
        font-weight: 600 !important;
        transition: all 0.18s ease;
        box-shadow: var(--card-shadow);
    }}
    div.stButton > button p, div.stDownloadButton > button p {{
        color: var(--btn-text) !important;
    }}
    div.stButton > button:hover, div.stDownloadButton > button:hover {{
        background: var(--btn-hover) !important;
        border-color: var(--accent) !important;
        color: var(--text) !important;
    }}
    div.stButton > button[kind="primary"] {{
        background: var(--accent-grad) !important;
        border: none !important;
        color: #FFFFFF !important;
    }}
    div.stButton > button[kind="primary"] p {{
        color: #FFFFFF !important;
    }}

    /* Formularze, inputy, selectbox i expander */
    [data-testid="stForm"] {{
        background: var(--card-bg) !important;
        border: 1px solid var(--card-border) !important;
        border-radius: 18px !important;
        padding: 14px !important;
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
        border-radius: 10px;
        padding: 10px 12px;
        font-size: 12px;
        color: var(--disclaimer-text);
        margin: 12px 0;
        line-height: 1.4;
    }}

    .timeline-row {{
        display: flex;
        gap: 10px;
        padding: 10px 12px;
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
        min-width: 58px;
        font-weight: 700;
        font-size: 12px;
        color: var(--accent-text);
    }}
    .timeline-day span {{
        color: var(--text-muted);
        font-weight: 400;
    }}
    .timeline-text {{
        font-size: 13px;
        color: var(--text-soft);
        line-height: 1.35;
    }}

    .tab-divider {{
        border: none;
        border-top: 1px solid var(--hr-color);
        margin: 14px 0 10px 0;
    }}
    .home-bar {{
        width: 134px;
        height: 5px;
        background: var(--home-bar);
        border-radius: 10px;
        margin: 18px auto 0 auto;
    }}
</style>
"""
