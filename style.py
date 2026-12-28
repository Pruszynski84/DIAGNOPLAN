def get_css(large_font: bool = False) -> str:
    base_font = "17px" if large_font else "14.5px"
    return f"""
<style>
    #MainMenu, footer, header {{visibility: hidden; height: 0;}}

    .stApp {{
        background: radial-gradient(circle at top, #131a29 0%, #050608 65%, #000000 100%);
        color: #F5F7FA;
        font-family: -apple-system, BlinkMacSystemFont, "SF Pro Display", "Segoe UI", Roboto, sans-serif;
    }}

    /* Ramka iPhone'a na ekranie komputera */
    .block-container {{
        max-width: 430px !important;
        padding: 14px 18px 28px 18px !important;
        margin: 18px auto !important;
        background-color: #000000 !important;
        border: 7px solid #23262F;
        border-radius: 48px;
        box-shadow: 0 28px 80px rgba(0, 0, 0, 0.85), inset 0 0 0 1px rgba(255,255,255,0.08);
        min-height: 820px;
        font-size: {base_font};
    }}

    /* Pełny ekran na telefonie */
    @media (max-width: 500px) {{
        .block-container {{
            max-width: 100% !important;
            margin: 0 !important;
            border: none !important;
            border-radius: 0 !important;
            min-height: 100vh;
            box-shadow: none !important;
        }}
    }}

    .ios-status {{
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 2px 10px 10px 10px;
        font-size: 12px;
        font-weight: 600;
        color: #E5E7EB;
    }}
    .dynamic-island {{
        width: 108px;
        height: 26px;
        background: #0B0D12;
        border: 1px solid #1E222D;
        border-radius: 20px;
        display: flex;
        align-items: center;
        justify-content: flex-end;
        padding-right: 10px;
    }}
    .island-cam {{
        width: 8px;
        height: 8px;
        border-radius: 50%;
        background: radial-gradient(circle, #1e3a8a, #05070d);
    }}

    .app-brand {{
        margin: 4px 0 14px 0;
    }}
    .app-title {{
        font-size: 24px;
        font-weight: 800;
        letter-spacing: 0.4px;
        background: linear-gradient(90deg, #FFFFFF 0%, #60A5FA 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 0;
        line-height: 1.15;
    }}
    .app-sub {{
        font-size: 12px;
        color: #8E95A5;
        margin-top: 2px;
        letter-spacing: 0.3px;
    }}

    .ios-push {{
        background: rgba(28, 31, 40, 0.92);
        border: 1px solid rgba(255, 255, 255, 0.12);
        border-radius: 20px;
        padding: 12px 14px;
        margin-bottom: 14px;
        backdrop-filter: blur(12px);
    }}
    .ios-push-top {{
        display: flex;
        justify-content: space-between;
        font-size: 11px;
        color: #9CA3AF;
        margin-bottom: 4px;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }}
    .ios-push-title {{
        font-weight: 700;
        color: #FFFFFF;
        font-size: 13.5px;
    }}
    .ios-push-body {{
        color: #D1D5DB;
        font-size: 12.5px;
        margin-top: 2px;
        line-height: 1.35;
    }}

    .oled-card {{
        background: #111318;
        border: 1px solid #1F2430;
        border-radius: 18px;
        padding: 14px 16px;
        margin-bottom: 12px;
    }}
    .oled-card h4 {{
        margin: 0 0 8px 0;
        font-size: 15px;
        color: #FFFFFF;
    }}
    .oled-card ul {{
        margin: 0;
        padding-left: 18px;
        color: #D1D5DB;
    }}
    .oled-card li {{
        margin-bottom: 6px;
        line-height: 1.4;
    }}

    .badge {{
        display: inline-block;
        padding: 3px 10px;
        border-radius: 999px;
        font-size: 11.5px;
        font-weight: 700;
        background: rgba(10, 132, 255, 0.18);
        color: #5AC8FA;
        border: 1px solid rgba(10, 132, 255, 0.35);
    }}
    .badge-urgent {{
        background: rgba(255, 159, 10, 0.18);
        color: #FFB340;
        border-color: rgba(255, 159, 10, 0.4);
    }}
    .badge-done {{
        background: rgba(48, 209, 88, 0.18);
        color: #30D158;
        border-color: rgba(48, 209, 88, 0.4);
    }}

    div.stButton > button {{
        background: #141720;
        color: #F9FAFB;
        border: 1px solid #252A38;
        border-radius: 18px;
        padding: 14px 10px;
        font-weight: 600;
        transition: all 0.18s ease;
    }}
    div.stButton > button:hover {{
        background: #1B2130;
        border-color: #0A84FF;
        color: #FFFFFF;
    }}
    div.stButton > button[kind="primary"] {{
        background: linear-gradient(135deg, #0A84FF, #0060DF);
        border: none;
        color: #FFFFFF;
    }}

    .stTextInput input, .stTextArea textarea, .stDateInput input, .stTimeInput input {{
        background-color: #141720 !important;
        color: #FFFFFF !important;
        border: 1px solid #262C3B !important;
        border-radius: 12px !important;
    }}
    label, .stRadio label, .stCheckbox label {{
        color: #E5E7EB !important;
    }}

    .disclaimer {{
        background: rgba(255, 159, 10, 0.08);
        border-left: 3px solid #FF9F0A;
        border-radius: 10px;
        padding: 10px 12px;
        font-size: 12px;
        color: #E5C99B;
        margin: 12px 0;
        line-height: 1.4;
    }}

    .timeline-row {{
        display: flex;
        gap: 10px;
        padding: 10px 12px;
        border-radius: 14px;
        background: #111318;
        border: 1px solid #1E2330;
        margin-bottom: 8px;
        align-items: flex-start;
    }}
    .timeline-row.critical {{
        border-color: rgba(10, 132, 255, 0.55);
        background: rgba(10, 132, 255, 0.08);
    }}
    .timeline-day {{
        min-width: 58px;
        font-weight: 700;
        font-size: 12px;
        color: #60A5FA;
    }}
    .timeline-text {{
        font-size: 13px;
        color: #E5E7EB;
        line-height: 1.35;
    }}

    .home-bar {{
        width: 134px;
        height: 5px;
        background: #3A3F4B;
        border-radius: 10px;
        margin: 18px auto 0 auto;
    }}
</style>
"""
