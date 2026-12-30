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
    "POZ": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="g_poz" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#0EA5A4"/>
          <stop offset="100%" stop-color="#0F766E"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#g_poz)"/>
      <path d="M18 17V27C18 33.5 22.8 38.5 29 38.5C35.2 38.5 40 33.5 40 27V17" stroke="#FFFFFF" stroke-width="3.6" stroke-linecap="round"/>
      <path d="M15 17H21M37 17H43" stroke="#CCFBF1" stroke-width="3.2" stroke-linecap="round"/>
      <path d="M29 38.5V43.5C29 48.2 32.8 52 37.5 52C42.2 52 46 48.2 46 43.5V39" stroke="#FFFFFF" stroke-width="3.6" stroke-linecap="round"/>
      <circle cx="46" cy="34.5" r="5" fill="#99F6E4" stroke="#FFFFFF" stroke-width="2.6"/>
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


# Dedykowane wektorowe ikony opcji / wariantów wewnątrz poszczególnych sekcji badań
VARIANT_SVGS = {
    "contrast_yes": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="vg_cy" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#0EA5E9"/>
          <stop offset="100%" stop-color="#1D4ED8"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#vg_cy)"/>
      <path d="M32 11C32 11 17 28 17 37.5C17 45.8 23.7 52.5 32 52.5C40.3 52.5 47 45.8 47 37.5C47 28 32 11 32 11Z" fill="#FFFFFF"/>
      <path d="M32 29.5V43.5M25 36.5H39" stroke="#0369A1" stroke-width="4" stroke-linecap="round"/>
      <circle cx="49" cy="16" r="4" fill="#BAE6FD"/>
    </svg>""",

    "contrast_no": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="vg_cn" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#64748B"/>
          <stop offset="100%" stop-color="#334155"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#vg_cn)"/>
      <path d="M32 13C32 13 19 28.5 19 37C19 44.2 24.8 50 32 50C39.2 50 45 44.2 45 37C45 28.5 32 13 32 13Z" stroke="#E2E8F0" stroke-width="3.6"/>
      <line x1="15" y1="49" x2="49" y2="15" stroke="#FFFFFF" stroke-width="4.4" stroke-linecap="round"/>
      <line x1="15" y1="49" x2="49" y2="15" stroke="#F87171" stroke-width="2" stroke-linecap="round"/>
    </svg>""",

    "pet_fdg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="vg_pfdg" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#F59E0B"/>
          <stop offset="100%" stop-color="#C2410C"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#vg_pfdg)"/>
      <polygon points="32,12 48,21 48,40 32,49 16,40 16,21" stroke="#FFFFFF" stroke-width="3.6" stroke-linejoin="round"/>
      <circle cx="32" cy="30.5" r="6" fill="#FEF08A"/>
      <circle cx="32" cy="12" r="3" fill="#FFFFFF"/>
      <circle cx="48" cy="40" r="3" fill="#FFFFFF"/>
      <circle cx="16" cy="40" r="3" fill="#FFFFFF"/>
    </svg>""",

    "pet_other": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="vg_poth" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#8B5CF6"/>
          <stop offset="100%" stop-color="#5B21B6"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#vg_poth)"/>
      <circle cx="32" cy="32" r="16" stroke="#DDD6FE" stroke-width="2.8" stroke-dasharray="5 4"/>
      <circle cx="32" cy="32" r="7.5" fill="#FFFFFF"/>
      <circle cx="48" cy="20" r="4" fill="#FDE047"/>
      <circle cx="16" cy="44" r="3.5" fill="#5EEAD4"/>
      <line x1="38" y1="27.5" x2="45" y2="22" stroke="#FFFFFF" stroke-width="2.4" stroke-linecap="round"/>
    </svg>""",

    "scyn_bones": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="vg_sb" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#9333EA"/>
          <stop offset="100%" stop-color="#581C87"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#vg_sb)"/>
      <path d="M21 20C18.5 17.5 19.5 13 23 13C25.5 13 27 15 27 17C29 17 31 18.5 31 21L43 33C45.5 33 47 35 47 37C49 37 51 38.5 51 41C51 44.5 46.5 45.5 44 43C46.5 45.5 45.5 50 42 50C39.5 50 38 48 38 46C36 46 34 44.5 34 42L22 30C19.5 30 18 28 18 26C16 26 14 24.5 14 22C14 18.5 18.5 17.5 21 20Z" fill="#FFFFFF"/>
      <path d="M48 13L49.5 17.5L54 19L49.5 20.5L48 25L46.5 20.5L42 19L46.5 17.5L48 13Z" fill="#FDE047"/>
    </svg>""",

    "scyn_organ": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="vg_so" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#D946EF"/>
          <stop offset="100%" stop-color="#86198F"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#vg_so)"/>
      <path d="M32 49C32 49 14 38 14 24.5C14 18.5 18.6 14 24.2 14C27.8 14 30.8 15.8 32 18.5C33.2 15.8 36.2 14 39.8 14C45.4 14 50 18.5 50 24.5C50 38 32 49 32 49Z" stroke="#FFFFFF" stroke-width="3.6" stroke-linejoin="round"/>
      <polyline points="18,31 25,31 28.5,24 33,38 37,29 40,31 46,31" stroke="#FDE047" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>""",

    "rtg_chest": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="vg_rc" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#38BDF8"/>
          <stop offset="100%" stop-color="#0369A1"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#vg_rc)"/>
      <line x1="32" y1="13" x2="32" y2="45" stroke="#FFFFFF" stroke-width="3.4" stroke-linecap="round"/>
      <path d="M29 22C21 22 15 28 15 38C15 44 18 47 23 47C27 47 29 44 29 39V22Z" stroke="#FFFFFF" stroke-width="3.2" fill="rgba(255,255,255,0.22)"/>
      <path d="M35 22C43 22 49 28 49 38C49 44 46 47 41 47C37 47 35 44 35 39V22Z" stroke="#FFFFFF" stroke-width="3.2" fill="rgba(255,255,255,0.22)"/>
    </svg>""",

    "rtg_spine": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="vg_rs" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#2563EB"/>
          <stop offset="100%" stop-color="#1E3A8A"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#vg_rs)"/>
      <rect x="23" y="12" width="18" height="7" rx="3.5" fill="#FFFFFF"/>
      <rect x="21" y="22.5" width="22" height="7" rx="3.5" fill="#FFFFFF"/>
      <rect x="21" y="33" width="22" height="7" rx="3.5" fill="#FFFFFF"/>
      <path d="M17 44C21 49 26 52 32 52C38 52 43 49 47 44" stroke="#93C5FD" stroke-width="4" stroke-linecap="round"/>
    </svg>""",

    "usg_abdomen": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="vg_ua" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#10B981"/>
          <stop offset="100%" stop-color="#047857"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#vg_ua)"/>
      <rect x="20" y="13" width="24" height="10" rx="5" fill="#FFFFFF"/>
      <path d="M16 32C20.5 36.5 26 38.8 32 38.8C38 38.8 43.5 36.5 48 32" stroke="#D1FAE5" stroke-width="3.2" stroke-linecap="round"/>
      <path d="M22 44.5C22 40.5 26.5 39 32 39C37.5 39 42 40.5 42 44.5C42 48.8 37.5 52 32 52C26.5 52 22 48.8 22 44.5Z" fill="#FFFFFF"/>
    </svg>""",

    "usg_superficial": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="vg_us" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#14B8A6"/>
          <stop offset="100%" stop-color="#0F766E"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#vg_us)"/>
      <path d="M15 34C20 22 27 22 32 32C37 42 44 42 49 30" stroke="#FFFFFF" stroke-width="4.2" stroke-linecap="round"/>
      <path d="M15 24C21 20 27 20 32 24C37 28 43 28 49 24" stroke="#99F6E4" stroke-width="2.6" stroke-linecap="round"/>
      <circle cx="32" cy="32" r="4.5" fill="#FDE047"/>
    </svg>""",

    "mmg_std": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="vg_ms" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#F43F5E"/>
          <stop offset="100%" stop-color="#BE185D"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#vg_ms)"/>
      <path d="M22 50L38.5 27.5C41.2 23.8 40.6 18.2 37.2 15.6C34.2 13.3 29.8 13.3 26.8 15.6C23.4 18.2 22.8 23.8 25.5 27.5L42 50" stroke="#FFFFFF" stroke-width="4.6" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>""",

    "mmg_implant": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="vg_mi" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#EC4899"/>
          <stop offset="100%" stop-color="#831843"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#vg_mi)"/>
      <path d="M32 12L49 19V31C49 42.5 41.8 49.8 32 53C22.2 49.8 15 42.5 15 31V19L32 12Z" stroke="#FFFFFF" stroke-width="3.6" stroke-linejoin="round"/>
      <circle cx="32" cy="32" r="8" fill="#FBCFE8"/>
      <path d="M28.5 32L31 34.5L36 29.5" stroke="#9D174D" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>""",

    "bio_thyroid": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="vg_bt" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#F59E0B"/>
          <stop offset="100%" stop-color="#B45309"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#vg_bt)"/>
      <path d="M26 22C21 15 14 19 14 29C14 39 19 46 25 43C28 41.5 29 37 32 37C35 37 36 41.5 39 43C45 46 50 39 50 29C50 19 43 15 38 22C36 24.8 34.5 27 32 27C29.5 27 28 24.8 26 22Z" fill="#FFFFFF"/>
      <line x1="51" y1="13" x2="36" y2="28" stroke="#FEF08A" stroke-width="3.4" stroke-linecap="round"/>
      <circle cx="35" cy="29" r="3" fill="#B45309"/>
    </svg>""",

    "bio_breast": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="vg_bb" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#FB7185"/>
          <stop offset="100%" stop-color="#BE123C"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#vg_bb)"/>
      <circle cx="30" cy="34" r="15" stroke="#FFFFFF" stroke-width="3.4"/>
      <circle cx="30" cy="34" r="6" fill="#FFFFFF"/>
      <line x1="51" y1="13" x2="34" y2="30" stroke="#FEF08A" stroke-width="3.8" stroke-linecap="round"/>
      <path d="M45 13H51V19" stroke="#FEF08A" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>""",

    "bio_breast_contrast": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="vg_bbc" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#A855F7"/>
          <stop offset="100%" stop-color="#1D4ED8"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#vg_bbc)"/>
      <circle cx="27" cy="36" r="13.5" stroke="#FFFFFF" stroke-width="3.2"/>
      <circle cx="27" cy="36" r="5" fill="#FFFFFF"/>
      <path d="M46 14C46 14 38.5 22.8 38.5 27.8C38.5 31.8 41.8 35 46 35C50.2 35 53.5 31.8 53.5 27.8C53.5 22.8 46 14 46 14Z" fill="#BAE6FD" stroke="#FFFFFF" stroke-width="2"/>
      <line x1="39" y1="24" x2="30" y2="33" stroke="#FEF08A" stroke-width="3.2" stroke-linecap="round"/>
    </svg>""",

    "anesthesia_yes": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="vg_ay" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#6366F1"/>
          <stop offset="100%" stop-color="#312E81"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#vg_ay)"/>
      <path d="M39 45C29.5 45 22 37.5 22 28C22 22.5 24.6 17.6 28.6 14.5C20.5 16 14.5 23 14.5 31.5C14.5 41.2 22.3 49 32 49C38.6 49 44.3 45.4 47.3 40C44.8 43.1 42.1 45 39 45Z" fill="#FFFFFF"/>
      <path d="M38 17H48L38 26H48" stroke="#C7D2FE" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M46 29H52L46 35H52" stroke="#E0E7FF" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>""",

    "anesthesia_no": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="vg_an" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#10B981"/>
          <stop offset="100%" stop-color="#047857"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#vg_an)"/>
      <circle cx="32" cy="32" r="18" stroke="#FFFFFF" stroke-width="3.6"/>
      <path d="M23.5 32.5L29.5 38.5L41.5 25.5" stroke="#FFFFFF" stroke-width="4.4" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>""",

    "blood_basic": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="vg_blb" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#EF4444"/>
          <stop offset="100%" stop-color="#991B1B"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#vg_blb)"/>
      <path d="M32 12C32 12 18 28.5 18 37.5C18 45.5 24.3 52 32 52C39.7 52 46 45.5 46 37.5C46 28.5 32 12 32 12Z" fill="#FFFFFF"/>
      <path d="M32 29V41M26 35H38" stroke="#B91C1C" stroke-width="3.6" stroke-linecap="round"/>
    </svg>""",

    "blood_thyroid": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="vg_blt" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#C084FC"/>
          <stop offset="100%" stop-color="#6B21A8"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#vg_blt)"/>
      <path d="M26 22C21 15 14 19 14 29C14 39 19 46 25 43C28 41.5 29 37 32 37C35 37 36 41.5 39 43C45 46 50 39 50 29C50 19 43 15 38 22C36 24.8 34.5 27 32 27C29.5 27 28 24.8 26 22Z" fill="#FFFFFF"/>
    </svg>""",

    "blood_ogtt": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="vg_blo" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#F59E0B"/>
          <stop offset="100%" stop-color="#B45309"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#vg_blo)"/>
      <path d="M14 48H50" stroke="#FDE68A" stroke-width="2.8" stroke-linecap="round"/>
      <path d="M16 42C22 42 25 18 32 18C39 18 42 36 48 40" stroke="#FFFFFF" stroke-width="4.2" stroke-linecap="round"/>
      <circle cx="32" cy="18" r="4" fill="#FEF08A"/>
      <circle cx="16" cy="42" r="3.2" fill="#FFFFFF"/>
      <circle cx="48" cy="40" r="3.2" fill="#FFFFFF"/>
    </svg>""",

    "blood_hormones": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="vg_blh" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#EC4899"/>
          <stop offset="100%" stop-color="#9D174D"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#vg_blh)"/>
      <circle cx="32" cy="32" r="17" stroke="#FFFFFF" stroke-width="3.4"/>
      <path d="M32 21V32L40 37" stroke="#FFFFFF" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/>
      <circle cx="48" cy="16" r="4" fill="#FDE047"/>
    </svg>""",

    "blood_coag": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="vg_blc" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#DC2626"/>
          <stop offset="100%" stop-color="#7F1D1D"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#vg_blc)"/>
      <path d="M32 12L48 19V31C48 42 41 49.5 32 52.5C23 49.5 16 42 16 31V19L32 12Z" stroke="#FFFFFF" stroke-width="3.6" stroke-linejoin="round"/>
      <path d="M32 23C32 23 25 31 25 35.5C25 39.4 28.1 42.5 32 42.5C35.9 42.5 39 39.4 39 35.5C39 31 32 23 32 23Z" fill="#FECACA"/>
    </svg>""",

    "blood_psa": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="vg_bpsa" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#2563EB"/>
          <stop offset="100%" stop-color="#1E3A8A"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#vg_bpsa)"/>
      <circle cx="27" cy="37" r="13" stroke="#FFFFFF" stroke-width="4"/>
      <line x1="36.5" y1="27.5" x2="49" y2="15" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round"/>
      <path d="M39 15H49V25" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>""",

    "marker_general": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="vg_mg" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#6366F1"/>
          <stop offset="100%" stop-color="#3730A3"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#vg_mg)"/>
      <path d="M23 14H41" stroke="#FFFFFF" stroke-width="3.6" stroke-linecap="round"/>
      <path d="M26 14V42C26 45.3 28.7 48 32 48C35.3 48 38 45.3 38 42V14" stroke="#FFFFFF" stroke-width="3.4" stroke-linejoin="round"/>
      <path d="M26 32H38V42C38 45.3 35.3 48 32 48C28.7 48 26 45.3 26 42V32Z" fill="#A5B4FC"/>
    </svg>""",

    "gen_blood": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="vg_gb" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#0891B2"/>
          <stop offset="100%" stop-color="#9F1239"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#vg_gb)"/>
      <path d="M17 14C17 23 31 23 31 32C31 41 17 41 17 50" stroke="#FFFFFF" stroke-width="3.6" stroke-linecap="round"/>
      <path d="M31 14C31 23 17 23 17 32C17 41 31 41 31 50" stroke="#A5F3FC" stroke-width="3.6" stroke-linecap="round"/>
      <path d="M45 20C45 20 36 31 36 37C36 42 40 46 45 46C50 46 54 42 54 37C54 31 45 20 45 20Z" fill="#FDA4AF" stroke="#FFFFFF" stroke-width="2.2"/>
    </svg>""",

    "gen_swab": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="vg_gs" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#06B6D4"/>
          <stop offset="100%" stop-color="#0F766E"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#vg_gs)"/>
      <line x1="16" y1="48" x2="39" y2="25" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round"/>
      <ellipse cx="43.5" cy="20.5" rx="8.5" ry="5.5" transform="rotate(-45 43.5 20.5)" fill="#FFFFFF"/>
      <circle cx="21" cy="22" r="3" fill="#A5F3FC"/>
      <circle cx="46" cy="42" r="3.5" fill="#99F6E4"/>
    </svg>""",

    "eeg_awake": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="vg_ea" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#3B82F6"/>
          <stop offset="100%" stop-color="#0284C7"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#vg_ea)"/>
      <circle cx="32" cy="22" r="7" fill="#FDE047"/>
      <line x1="32" y1="10" x2="32" y2="12.5" stroke="#FDE047" stroke-width="2.6" stroke-linecap="round"/>
      <line x1="20" y1="22" x2="22.5" y2="22" stroke="#FDE047" stroke-width="2.6" stroke-linecap="round"/>
      <line x1="41.5" y1="22" x2="44" y2="22" stroke="#FDE047" stroke-width="2.6" stroke-linecap="round"/>
      <polyline points="11,44 19,44 23,35 28,51 33,31 38,48 42,40 46,44 53,44" stroke="#FFFFFF" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>""",

    "eeg_sleep": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="vg_es" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#4338CA"/>
          <stop offset="100%" stop-color="#1E1B4B"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#vg_es)"/>
      <path d="M36 29C31 29 27 25 27 20C27 17 28.4 14.4 30.6 12.8C26 13.5 22.5 17.5 22.5 22.3C22.5 27.6 26.8 32 32.1 32C35.8 32 39 29.9 40.6 26.8C39.2 28.2 37.7 29 36 29Z" fill="#FDE047"/>
      <polyline points="11,45 19,45 23,36 28,52 33,33 38,49 42,41 46,45 53,45" stroke="#FFFFFF" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>""",

    "emg_std": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="vg_emg" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#F59E0B"/>
          <stop offset="100%" stop-color="#B45309"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#vg_emg)"/>
      <path d="M35 11L19 34H31L27 53L45 29H33L35 11Z" fill="#FFFFFF" stroke="#FFFFFF" stroke-width="1.5" stroke-linejoin="round"/>
    </svg>""",

    "comp_all": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="vg_call" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#0F9085"/>
          <stop offset="100%" stop-color="#0F2840"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#vg_call)"/>
      <circle cx="29" cy="29" r="14" stroke="#FFFFFF" stroke-width="4"/>
      <line x1="39.5" y1="39.5" x2="51" y2="51" stroke="#5EEAD4" stroke-width="5" stroke-linecap="round"/>
      <circle cx="29" cy="29" r="5" fill="#99F6E4"/>
    </svg>""",

    "comp_objects": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="vg_cobj" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#38BDF8"/>
          <stop offset="100%" stop-color="#1E40AF"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#vg_cobj)"/>
      <rect x="14" y="14" width="36" height="36" rx="8" stroke="#FFFFFF" stroke-width="3.6" fill="rgba(255,255,255,0.18)"/>
      <line x1="32" y1="14" x2="32" y2="50" stroke="#FFFFFF" stroke-width="2.6"/>
      <line x1="14" y1="32" x2="50" y2="32" stroke="#FFFFFF" stroke-width="2.6"/>
      <line x1="19" y1="25" x2="26" y2="18" stroke="#BAE6FD" stroke-width="2.4" stroke-linecap="round"/>
      <line x1="38" y1="45" x2="45" y2="38" stroke="#BAE6FD" stroke-width="2.4" stroke-linecap="round"/>
    </svg>""",

    "comp_animals": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="vg_cani" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#8B5CF6"/>
          <stop offset="100%" stop-color="#4C1D95"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#vg_cani)"/>
      <path d="M18 22L24 14L29 19H35L40 14L46 22C49 26 50 32 48 39C46 46 40 50 32 50C24 50 18 46 16 39C14 32 15 26 18 22Z" stroke="#FFFFFF" stroke-width="3.4" stroke-linejoin="round"/>
      <circle cx="25" cy="30" r="5" fill="#FFFFFF"/>
      <circle cx="39" cy="30" r="5" fill="#FFFFFF"/>
      <circle cx="25" cy="30" r="2.2" fill="#4C1D95"/>
      <circle cx="39" cy="30" r="2.2" fill="#4C1D95"/>
      <path d="M29 36L32 41L35 36H29Z" fill="#FDE047"/>
    </svg>""",

    "comp_nature": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="vg_cnat" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#10B981"/>
          <stop offset="100%" stop-color="#065F46"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#vg_cnat)"/>
      <path d="M48 15C30 15 17 26 17 44C17 46 17.5 48 18 49C19 49.5 21 50 23 50C41 50 50 37 48 15Z" fill="rgba(255,255,255,0.22)" stroke="#FFFFFF" stroke-width="3.6" stroke-linejoin="round"/>
      <path d="M16 50L40 24" stroke="#FFFFFF" stroke-width="3.4" stroke-linecap="round"/>
      <path d="M28 37L26 27M34 31L43 32" stroke="#A7F3D0" stroke-width="2.6" stroke-linecap="round"/>
    </svg>""",

    "comp_food": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="vg_cfoo" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#F59E0B"/>
          <stop offset="100%" stop-color="#B45309"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#vg_cfoo)"/>
      <circle cx="24" cy="24" r="7" fill="#FFFFFF"/>
      <circle cx="38" cy="22" r="8" fill="#FEF3C7"/>
      <circle cx="32" cy="34" r="8.5" fill="#FFFFFF"/>
      <circle cx="22" cy="37" r="6.5" fill="#FDE68A"/>
      <circle cx="42" cy="36" r="7" fill="#FFFFFF"/>
      <circle cx="32" cy="46" r="6" fill="#FEF3C7"/>
    </svg>""",


    "poz_doctor": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="vg_pdoc" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#0EA5A4"/>
          <stop offset="100%" stop-color="#0F766E"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#vg_pdoc)"/>
      <circle cx="32" cy="22" r="8.5" fill="#FFFFFF"/>
      <path d="M16 49C16 40.5 23 35 32 35C41 35 48 40.5 48 49" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round"/>
      <path d="M32 39V47M28 43H36" stroke="#99F6E4" stroke-width="3" stroke-linecap="round"/>
    </svg>""",

    "poz_decl": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="vg_pdec" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#2563EB"/>
          <stop offset="100%" stop-color="#1E40AF"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#vg_pdec)"/>
      <rect x="17" y="13" width="30" height="38" rx="5" fill="rgba(255,255,255,0.18)" stroke="#FFFFFF" stroke-width="3"/>
      <path d="M23 23H41M23 31H37M23 39H33" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round"/>
      <path d="M36 41L40 45L48 36" stroke="#93C5FD" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>""",

    "poz_nurse": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" fill="none">
      <defs>
        <linearGradient id="vg_pnur" x1="0" y1="0" x2="64" y2="64" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stop-color="#10B981"/>
          <stop offset="100%" stop-color="#047857"/>
        </linearGradient>
      </defs>
      <rect width="64" height="64" rx="16" fill="url(#vg_pnur)"/>
      <rect x="15" y="19" width="34" height="28" rx="6" fill="rgba(255,255,255,0.18)" stroke="#FFFFFF" stroke-width="3"/>
      <path d="M25 19V15C25 13.5 26.2 12.5 27.5 12.5H36.5C37.8 12.5 39 13.5 39 15V19" stroke="#FFFFFF" stroke-width="3"/>
      <path d="M32 26V40M25 33H39" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round"/>
    </svg>""",
}


def get_variant_svg_data_uri(icon_id: str) -> str:
    svg = VARIANT_SVGS.get(icon_id, DEFAULT_SVG).strip()
    b64 = base64.b64encode(svg.encode("utf-8")).decode("ascii")
    return f"data:image/svg+xml;base64,{b64}"
