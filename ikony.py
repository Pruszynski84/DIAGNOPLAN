import base64

# Czytelne, wektorowe loga medyczne (SVG 64x64) dla każdego z 16 badań.
# Każda ikona ma własne tło w formie zaokrąglonego kafelka, dzięki czemu
# wygląda ostro zarówno w motywie jasnym, jak i ciemnym.

EXAM_SVGS = {
    "TK": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="g_tk" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#1D8CF8"/>
          <stop offset="100%" stop-color="#0B4FBF"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#g_tk)"/>
      <circle cx="32" cy="29" r="17" stroke="#FFFFFF" stroke-width="4.2"/>
      <circle cx="32" cy="29" r="9.5" stroke="#BAE6FD" stroke-width="2.4" stroke-dasharray="4 3"/>
      <line x1="19" y1="29" x2="45" y2="29" stroke="#7DD3FC" stroke-width="2" stroke-linecap="round"/>
      <rect x="20" y="45" width="24" height="5.5" rx="2.75" fill="#FFFFFF"/>
      <rect x="26" y="34" width="12" height="5" rx="2.5" fill="#FFFFFF"/>
    </svg>""",

    "MR": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="g_mr" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#14B8A6"/>
          <stop offset="100%" stop-color="#0F766E"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#g_mr)"/>
      <path d="M21 16V33C21 39.6 25.9 45 32 45C38.1 45 43 39.6 43 33V16" stroke="#FFFFFF" stroke-width="6.5" stroke-linecap="round"/>
      <line x1="17.8" y1="21.5" x2="24.2" y2="21.5" stroke="#0F766E" stroke-width="2.6"/>
      <line x1="39.8" y1="21.5" x2="46.2" y2="21.5" stroke="#0F766E" stroke-width="2.6"/>
      <path d="M13 28C11.5 31 11.5 35 13 38" stroke="#99F6E4" stroke-width="2.6" stroke-linecap="round"/>
      <path d="M51 28C52.5 31 52.5 35 51 38" stroke="#99F6E4" stroke-width="2.6" stroke-linecap="round"/>
      <circle cx="32" cy="52" r="2.2" fill="#CCFBF1"/>
    </svg>""",

    "PET": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="g_pet" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#F59E0B"/>
          <stop offset="100%" stop-color="#C2410C"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#g_pet)"/>
      <ellipse cx="32" cy="32" rx="20" ry="8.5" stroke="#FFFFFF" stroke-width="2.8" transform="rotate(30 32 32)"/>
      <ellipse cx="32" cy="32" rx="20" ry="8.5" stroke="#FFFFFF" stroke-width="2.8" transform="rotate(-30 32 32)"/>
      <ellipse cx="32" cy="32" rx="20" ry="8.5" stroke="#FDE68A" stroke-width="2.6" transform="rotate(90 32 32)"/>
      <circle cx="32" cy="32" r="5" fill="#FFFFFF"/>
    </svg>""",

    "SCYNTYGRAFIA": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="g_scyn" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#A855F7"/>
          <stop offset="100%" stop-color="#6B21A8"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#g_scyn)"/>
      <path d="M32 11L36.2 25.8L51 30L36.2 34.2L32 49L27.8 34.2L13 30L27.8 25.8L32 11Z" fill="#FFFFFF"/>
      <circle cx="46.5" cy="17.5" r="3" fill="#E9D5FF"/>
      <circle cx="17.5" cy="46.5" r="2.6" fill="#E9D5FF"/>
      <circle cx="47.5" cy="45.5" r="2.2" fill="#F3E8FF"/>
    </svg>""",

    "RTG": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="g_rtg" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#0EA5E9"/>
          <stop offset="100%" stop-color="#0369A1"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#g_rtg)"/>
      <rect x="13" y="11" width="38" height="42" rx="6" stroke="#FFFFFF" stroke-width="3"/>
      <line x1="32" y1="17" x2="32" y2="47" stroke="#FFFFFF" stroke-width="3.4" stroke-linecap="round"/>
      <path d="M21 22C24.5 21 28 21.5 32 23C36 21.5 39.5 21 43 22" stroke="#E0F2FE" stroke-width="3" stroke-linecap="round"/>
      <path d="M20 29.5C24 28.5 28 29 32 30.5C36 29 40 28.5 44 29.5" stroke="#E0F2FE" stroke-width="3" stroke-linecap="round"/>
      <path d="M21.5 37C25 36.2 28.5 36.7 32 38C35.5 36.7 39 36.2 42.5 37" stroke="#E0F2FE" stroke-width="3" stroke-linecap="round"/>
      <path d="M25 44C27.5 43.5 29.8 43.8 32 44.6C34.2 43.8 36.5 43.5 39 44" stroke="#BAE6FD" stroke-width="2.6" stroke-linecap="round"/>
    </svg>""",

    "USG": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="g_usg" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#10B981"/>
          <stop offset="100%" stop-color="#047857"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#g_usg)"/>
      <rect x="27" y="10" width="10" height="10" rx="3" fill="#FFFFFF"/>
      <path d="M22 20H42L45 27C45 29.2 43.2 31 41 31H23C20.8 31 19 29.2 19 27L22 20Z" fill="#FFFFFF"/>
      <path d="M23 37C25.5 39.8 28.6 41.2 32 41.2C35.4 41.2 38.5 39.8 41 37" stroke="#D1FAE5" stroke-width="3.2" stroke-linecap="round"/>
      <path d="M17.5 43C21.4 47.2 26.4 49.4 32 49.4C37.6 49.4 42.6 47.2 46.5 43" stroke="#FFFFFF" stroke-width="3.4" stroke-linecap="round"/>
    </svg>""",

    "MAMMOGRAFIA": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="g_mmg" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#F43F5E"/>
          <stop offset="100%" stop-color="#BE185D"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#g_mmg)"/>
      <path d="M22 50L38.5 27.5C41.2 23.8 40.6 18.2 37.2 15.6C34.2 13.3 29.8 13.3 26.8 15.6C23.4 18.2 22.8 23.8 25.5 27.5L42 50" stroke="#FFFFFF" stroke-width="4.6" stroke-linecap="round" stroke-linejoin="round"/>
      <circle cx="32" cy="21" r="2.2" fill="#FECDD3"/>
    </svg>""",

    "MAMMOGRAFIA_CESM": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="g_cesm" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#EC4899"/>
          <stop offset="55%" stop-color="#7C3AED"/>
          <stop offset="100%" stop-color="#0284C7"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#g_cesm)"/>
      <path d="M16 49L30.5 28.5C32.8 25.2 32.3 20.2 29.3 17.8C26.7 15.8 22.8 15.8 20.2 17.8C17.2 20.2 16.7 25.2 19 28.5L33 49" stroke="#FFFFFF" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M46.5 18C46.5 18 39 27.2 39 32.5C39 36.6 42.4 40 46.5 40C50.6 40 54 36.6 54 32.5C54 27.2 46.5 18 46.5 18Z" fill="#BAE6FD" stroke="#FFFFFF" stroke-width="2.2"/>
      <path d="M46.5 29.5V35.5M43.5 32.5H49.5" stroke="#0369A1" stroke-width="2.2" stroke-linecap="round"/>
    </svg>""",

    "BIOPSJA": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="g_bio" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#FB923C"/>
          <stop offset="100%" stop-color="#C2410C"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#g_bio)"/>
      <circle cx="30" cy="34" r="16" stroke="#FFFFFF" stroke-width="3.2"/>
      <circle cx="30" cy="34" r="8" stroke="#FED7AA" stroke-width="2.4"/>
      <circle cx="30" cy="34" r="3.2" fill="#FFFFFF"/>
      <line x1="30" y1="13" x2="30" y2="21" stroke="#FFFFFF" stroke-width="2.8" stroke-linecap="round"/>
      <line x1="30" y1="47" x2="30" y2="55" stroke="#FFFFFF" stroke-width="2.8" stroke-linecap="round"/>
      <line x1="9" y1="34" x2="17" y2="34" stroke="#FFFFFF" stroke-width="2.8" stroke-linecap="round"/>
      <line x1="43" y1="34" x2="51" y2="34" stroke="#FFFFFF" stroke-width="2.8" stroke-linecap="round"/>
      <line x1="52" y1="12" x2="34.5" y2="29.5" stroke="#FFFFFF" stroke-width="3.6" stroke-linecap="round"/>
      <path d="M46 12H52V18" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>""",

    "KOLONOSKOPIA": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="g_kol" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#22C55E"/>
          <stop offset="100%" stop-color="#15803D"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#g_kol)"/>
      <path d="M18 44V24C18 19 21.8 16 26.5 16H37.5C42.2 16 46 19 46 24V38C46 42.5 42.5 45.5 38 45.5H33.5C31.5 45.5 30 47 30 49V52" stroke="#FFFFFF" stroke-width="5.2" stroke-linecap="round" stroke-linejoin="round"/>
      <circle cx="24" cy="24" r="2.2" fill="#BBF7D0"/>
      <circle cx="32" cy="24" r="2.2" fill="#BBF7D0"/>
      <circle cx="40" cy="24" r="2.2" fill="#BBF7D0"/>
      <circle cx="30" cy="52" r="2.8" fill="#FEF08A"/>
    </svg>""",

    "GASTROSKOPIA": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="g_gas" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#EF4444"/>
          <stop offset="100%" stop-color="#B91C1C"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#g_gas)"/>
      <path d="M27 12V20C27 22.8 24.5 24.5 21.5 25.5C16.5 27.2 15 33.5 16.5 39.5C18.2 46.2 24.5 50 32.5 49.5C41 49 47.5 43.2 47.5 34.5C47.5 26.8 42.2 21.8 36 21.8C32.8 21.8 31 20.4 31 17.8V12" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M29 14V25C29 31.5 33.5 35.5 38 35.5" stroke="#FECACA" stroke-width="2.6" stroke-linecap="round"/>
      <circle cx="38.5" cy="35.5" r="3" fill="#FEF08A"/>
    </svg>""",

    "BADANIA_KRWI": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="g_krew" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#E11D48"/>
          <stop offset="100%" stop-color="#881337"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#g_krew)"/>
      <path d="M32 12C32 12 18 28.5 18 37.5C18 45.5 24.3 52 32 52C39.7 52 46 45.5 46 37.5C46 28.5 32 12 32 12Z" fill="#FFFFFF"/>
      <path d="M26 38.5C26 42 28.5 44.5 32 45" stroke="#FDA4AF" stroke-width="3" stroke-linecap="round"/>
      <path d="M32 29V41M26 35H38" stroke="#BE123C" stroke-width="3.4" stroke-linecap="round"/>
    </svg>""",

    "MARKERY": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="g_mark" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#6366F1"/>
          <stop offset="100%" stop-color="#3730A3"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#g_mark)"/>
      <path d="M23 13H41" stroke="#FFFFFF" stroke-width="3.6" stroke-linecap="round"/>
      <path d="M26 13V42C26 45.3 28.7 48 32 48C35.3 48 38 45.3 38 42V13" stroke="#FFFFFF" stroke-width="3.4" stroke-linejoin="round"/>
      <path d="M26 32H38V42C38 45.3 35.3 48 32 48C28.7 48 26 45.3 26 42V32Z" fill="#A5B4FC"/>
      <circle cx="31" cy="39" r="2.2" fill="#FFFFFF"/>
      <circle cx="34.5" cy="43" r="1.5" fill="#FFFFFF"/>
      <circle cx="47" cy="21" r="4" stroke="#C7D2FE" stroke-width="2.4"/>
      <circle cx="17" cy="28" r="3" fill="#C7D2FE"/>
      <line x1="20" y1="28" x2="25" y2="28" stroke="#C7D2FE" stroke-width="2"/>
    </svg>""",

    "GENETYCZNE": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="g_gen" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#06B6D4"/>
          <stop offset="100%" stop-color="#0E7490"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#g_gen)"/>
      <path d="M21 12C21 22 43 22 43 32C43 42 21 42 21 52" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round"/>
      <path d="M43 12C43 22 21 22 21 32C21 42 43 42 43 52" stroke="#A5F3FC" stroke-width="4" stroke-linecap="round"/>
      <line x1="24" y1="17" x2="40" y2="17" stroke="#E0F2FE" stroke-width="2.6" stroke-linecap="round"/>
      <line x1="25" y1="32" x2="39" y2="32" stroke="#FFFFFF" stroke-width="2.8" stroke-linecap="round"/>
      <line x1="24" y1="47" x2="40" y2="47" stroke="#E0F2FE" stroke-width="2.6" stroke-linecap="round"/>
    </svg>""",

    "EEG": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="g_eeg" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#3B82F6"/>
          <stop offset="100%" stop-color="#1E3A8A"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#g_eeg)"/>
      <path d="M18 35C14.5 34.5 13 31 14 27.5C15 24 17.5 22.5 19.5 22C20.5 17 25 14 30 15C31.2 15.2 32 16 32 16C32 16 32.8 15.2 34 15C39 14 43.5 17 44.5 22C46.5 22.5 49 24 50 27.5C51 31 49.5 34.5 46 35" stroke="#BFDBFE" stroke-width="3" stroke-linecap="round"/>
      <polyline points="11,42 19,42 23,31 28,50 33,24 38,47 42,37 46,42 53,42" stroke="#FFFFFF" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/>
      <circle cx="24" cy="18" r="2.2" fill="#FFFFFF"/>
      <circle cx="40" cy="18" r="2.2" fill="#FFFFFF"/>
    </svg>""",

    "EMG": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="g_emg" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#F59E0B"/>
          <stop offset="100%" stop-color="#B45309"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#g_emg)"/>
      <path d="M35 11L19 34H31L27 53L45 29H33L35 11Z" fill="#FFFFFF" stroke="#FFFFFF" stroke-width="1.5" stroke-linejoin="round"/>
      <path d="M12 21C14.5 18 17.5 16 21 15" stroke="#FDE68A" stroke-width="2.6" stroke-linecap="round"/>
      <path d="M52 43C49.5 46 46.5 48 43 49" stroke="#FDE68A" stroke-width="2.6" stroke-linecap="round"/>
    </svg>""",
}

DEFAULT_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
  <rect width="64" height="64" rx="16" fill="#0F9085"/>
  <path d="M32 18V46M18 32H46" stroke="#FFFFFF" stroke-width="5.5" stroke-linecap="round"/>
</svg>"""


def get_exam_svg_data_uri(exam_key: str) -> str:
    svg = EXAM_SVGS.get(exam_key, DEFAULT_SVG).strip()
    b64 = base64.b64encode(svg.encode("utf-8")).decode("ascii")
    return f"data:image/svg+xml;base64,{b64}"
