import json
import math
import unicodedata
import urllib.parse
import urllib.request
from functools import lru_cache

# Baza sprawdzonych placówek diagnostycznych (Grupa POLMED / POLMED Diagnostyka oraz Radomskie Centrum Onkologii).
# Każda placówka zawiera wyłącznie zweryfikowane dane, współrzędne miejscowości oraz bezpośredni link do oficjalnej strony.

FACILITIES = [
    # ============================================================
    # RADOMSKIE CENTRUM ONKOLOGII
    # ============================================================
    {
        "id": "rco_radom",
        "name": "Radomskie Centrum Onkologii",
        "group": "Radomskie Centrum Onkologii",
        "group_badge": "RCO • NFZ i komercyjnie",
        "city": "Radom",
        "lat": 51.4027,
        "lon": 21.1471,
        "address": "ul. Uniwersytecka 6A, 26-600 Radom",
        "phone": "48 377 90 20",
        "hours": "Rejestracja telefoniczna oraz ePortal Pacjenta",
        "url": "https://onkologiaradom.pl/",
        "url_label": "Strona RCO",
        "secondary_url": "https://onkologiaradom.pl/kontakt/",
        "secondary_label": "Kontakt i rejestracja",
        "exams": [
            "TK",
            "MR",
            "PET",
            "RTG",
            "USG",
            "MAMMOGRAFIA",
            "MAMMOGRAFIA_CESM",
            "BIOPSJA",
            "KOLONOSKOPIA",
            "GASTROSKOPIA",
            "BADANIA_KRWI",
            "MARKERY",
        ],
        "note": (
            "Zakład Diagnostyki Obrazowej (w tym PET-CT na NFZ, TK, MR, mammografia, CESM, biopsje), "
            "pracownia endoskopowa (m.in. bezpłatna kolonoskopia przesiewowa w znieczuleniu) oraz "
            "Zakład Diagnostyki Laboratoryjnej i Punkt Pobrań."
        ),
    },
    {
        "id": "rcr_radom",
        "name": "Radomskie Centrum Rodziny (POZ)",
        "group": "Radomskie Centrum Rodziny",
        "group_badge": "POZ • NFZ",
        "city": "Radom",
        "lat": 51.4027,
        "lon": 21.1471,
        "address": "ul. Uniwersytecka 6A, 26-600 Radom",
        "phone": "48 377 90 20",
        "hours": "Rejestracja telefoniczna oraz ePortal Pacjenta",
        "url": "https://onkologiaradom.pl/",
        "url_label": "Strona Radomskiego Centrum Rodziny",
        "secondary_url": "https://onkologiaradom.pl/kontakt/",
        "secondary_label": "Kontakt i rejestracja",
        "exams": ["POZ", "BADANIA_KRWI", "USG"],
        "note": (
            "Podstawowa Opieka Zdrowotna (POZ) w ramach NFZ: lekarz rodzinny, internista, pediatra, "
            "pielęgniarka i położna POZ, e-recepty, e-skierowania, e-zwolnienia (L4), szczepienia ochronne, "
            "bilanse zdrowia oraz badania z koszyka POZ."
        ),
    },
    # ============================================================
    # POLMED DIAGNOSTYKA (12 PRACOWNI DIAGNOSTYKI OBRAZOWEJ)
    # ============================================================
    {
        "id": "pd_brodnica",
        "name": "POLMED Diagnostyka Brodnica",
        "group": "POLMED Diagnostyka",
        "group_badge": "POLMED Diagnostyka",
        "city": "Brodnica",
        "lat": 53.2597,
        "lon": 19.3961,
        "address": "Centrum Diagnostyki Obrazowej • Brodnica",
        "phone": "+48 663 000 020",
        "hours": "Rejestracja centralna (NFZ i prywatnie)",
        "url": "https://polmeddiagnostyka.pl/",
        "url_label": "Strona POLMED Diagnostyka",
        "secondary_url": "https://polmed.pl/placowki/?typ=diagnostics",
        "secondary_label": "Lista placówek POLMED",
        "exams": ["MR", "USG"],
        "note": "Rezonans magnetyczny (MRI) oraz USG. Dokładny adres i terminy na stronie placówki.",
    },
    {
        "id": "pd_gizycko",
        "name": "POLMED Diagnostyka Giżycko",
        "group": "POLMED Diagnostyka",
        "group_badge": "POLMED Diagnostyka",
        "city": "Giżycko",
        "lat": 54.0381,
        "lon": 21.7644,
        "address": "Centrum Diagnostyki Obrazowej • Giżycko",
        "phone": "+48 663 000 020",
        "hours": "Rejestracja centralna (NFZ i prywatnie)",
        "url": "https://polmeddiagnostyka.pl/",
        "url_label": "Strona POLMED Diagnostyka",
        "secondary_url": "https://polmed.pl/placowki/?typ=diagnostics",
        "secondary_label": "Lista placówek POLMED",
        "exams": ["MR"],
        "note": "Pracownia rezonansu magnetycznego (MRI). Dokładny adres i rezerwacja na stronie placówki.",
    },
    {
        "id": "pd_glogow_kosciuszki",
        "name": "Starmedica Diagnostics Głogów (ul. Kościuszki)",
        "group": "POLMED Diagnostyka",
        "group_badge": "POLMED Diagnostyka",
        "city": "Głogów",
        "lat": 51.6636,
        "lon": 16.0845,
        "address": "ul. Kościuszki • Głogów",
        "phone": "+48 663 000 020",
        "hours": "Rejestracja centralna (NFZ i prywatnie)",
        "url": "https://polmeddiagnostyka.pl/",
        "url_label": "Strona POLMED Diagnostyka",
        "secondary_url": "https://polmed.pl/placowki/?typ=diagnostics",
        "secondary_label": "Lista placówek POLMED",
        "exams": ["MR"],
        "note": "Pracownia rezonansu magnetycznego (MRI) należąca do Grupy POLMED.",
    },
    {
        "id": "pd_glogow_plutona",
        "name": "Starmedica Diagnostics Głogów (ul. Plutona)",
        "group": "POLMED Diagnostyka",
        "group_badge": "POLMED Diagnostyka",
        "city": "Głogów",
        "lat": 51.6636,
        "lon": 16.0845,
        "address": "ul. Plutona • Głogów",
        "phone": "+48 663 000 020",
        "hours": "Rejestracja centralna (NFZ i prywatnie)",
        "url": "https://polmeddiagnostyka.pl/",
        "url_label": "Strona POLMED Diagnostyka",
        "secondary_url": "https://polmed.pl/placowki/?typ=diagnostics",
        "secondary_label": "Lista placówek POLMED",
        "exams": ["MR"],
        "note": "Pracownia rezonansu magnetycznego (MRI) należąca do Grupy POLMED.",
    },
    {
        "id": "pd_gorzow",
        "name": "POLMED Diagnostyka Gorzów Wielkopolski",
        "group": "POLMED Diagnostyka",
        "group_badge": "POLMED Diagnostyka",
        "city": "Gorzów Wielkopolski",
        "lat": 52.7368,
        "lon": 15.2288,
        "address": "Centrum Diagnostyki Obrazowej • Gorzów Wielkopolski",
        "phone": "+48 663 000 020",
        "hours": "Rejestracja centralna (NFZ i prywatnie)",
        "url": "https://polmeddiagnostyka.pl/",
        "url_label": "Strona POLMED Diagnostyka",
        "secondary_url": "https://polmed.pl/placowki/?typ=diagnostics",
        "secondary_label": "Lista placówek POLMED",
        "exams": ["MR", "TK", "USG", "MAMMOGRAFIA", "RTG"],
        "note": "Pełna diagnostyka obrazowa: rezonans (MRI), tomografia (TK), USG, mammografia oraz RTG.",
    },
    {
        "id": "pd_legnica",
        "name": "POLMED Diagnostyka Legnica",
        "group": "POLMED Diagnostyka",
        "group_badge": "POLMED Diagnostyka",
        "city": "Legnica",
        "lat": 51.2070,
        "lon": 16.1553,
        "address": "Centrum Diagnostyki Obrazowej • Legnica",
        "phone": "+48 663 000 020",
        "hours": "Rejestracja centralna (NFZ i prywatnie)",
        "url": "https://polmeddiagnostyka.pl/",
        "url_label": "Strona POLMED Diagnostyka",
        "secondary_url": "https://polmed.pl/placowki/?typ=diagnostics",
        "secondary_label": "Lista placówek POLMED",
        "exams": ["MR", "TK", "USG"],
        "note": "Rezonans magnetyczny (MRI), tomografia komputerowa (TK) oraz USG.",
    },
    {
        "id": "pd_mlawa",
        "name": "POLMED Diagnostyka Mława",
        "group": "POLMED Diagnostyka",
        "group_badge": "POLMED Diagnostyka",
        "city": "Mława",
        "lat": 53.1125,
        "lon": 20.3849,
        "address": "Centrum Diagnostyki Obrazowej • Mława",
        "phone": "+48 663 000 020",
        "hours": "Rejestracja centralna (NFZ i prywatnie)",
        "url": "https://polmeddiagnostyka.pl/",
        "url_label": "Strona POLMED Diagnostyka",
        "secondary_url": "https://polmed.pl/placowki/?typ=diagnostics",
        "secondary_label": "Lista placówek POLMED",
        "exams": ["MR"],
        "note": "Pracownia rezonansu magnetycznego (MRI) oraz poradnie specjalistyczne.",
    },
    {
        "id": "pd_plock",
        "name": "POLMED Diagnostyka Centrum Medyczne Magnetica Płock",
        "group": "POLMED Diagnostyka",
        "group_badge": "POLMED Diagnostyka",
        "city": "Płock",
        "lat": 52.5463,
        "lon": 19.7065,
        "address": "Centrum Medyczne Magnetica • Płock",
        "phone": "+48 663 000 020",
        "hours": "Rejestracja centralna (NFZ i prywatnie)",
        "url": "https://polmeddiagnostyka.pl/",
        "url_label": "Strona POLMED Diagnostyka",
        "secondary_url": "https://polmed.pl/placowki/?typ=diagnostics",
        "secondary_label": "Lista placówek POLMED",
        "exams": ["MR", "TK", "USG", "KOLONOSKOPIA", "GASTROSKOPIA"],
        "note": "Rezonans (MRI), tomografia (TK), USG oraz pracownia endoskopowa (gastroskopia i kolonoskopia).",
    },
    {
        "id": "pd_pulawy",
        "name": "POLMED Diagnostyka Puławy",
        "group": "POLMED Diagnostyka",
        "group_badge": "POLMED Diagnostyka",
        "city": "Puławy",
        "lat": 51.4166,
        "lon": 21.9694,
        "address": "Centrum Diagnostyki Obrazowej • Puławy",
        "phone": "+48 663 000 020",
        "hours": "Rejestracja centralna (NFZ i prywatnie)",
        "url": "https://polmeddiagnostyka.pl/",
        "url_label": "Strona POLMED Diagnostyka",
        "secondary_url": "https://polmed.pl/placowki/?typ=diagnostics",
        "secondary_label": "Lista placówek POLMED",
        "exams": ["MR"],
        "note": "Pracownia rezonansu magnetycznego (MRI). Dokładny adres i terminy na stronie placówki.",
    },
    {
        "id": "pd_stargard",
        "name": "POLMED Diagnostyka Stargard",
        "group": "POLMED Diagnostyka",
        "group_badge": "POLMED Diagnostyka",
        "city": "Stargard",
        "lat": 53.3365,
        "lon": 15.0504,
        "address": "Centrum Diagnostyki Obrazowej • Stargard",
        "phone": "+48 663 000 020",
        "hours": "Rejestracja centralna (NFZ i prywatnie)",
        "url": "https://polmeddiagnostyka.pl/",
        "url_label": "Strona POLMED Diagnostyka",
        "secondary_url": "https://polmed.pl/placowki/?typ=diagnostics",
        "secondary_label": "Lista placówek POLMED",
        "exams": ["MR", "TK"],
        "note": "Pracownia rezonansu magnetycznego (MRI) i tomografii komputerowej (TK).",
    },
    {
        "id": "pd_srem",
        "name": "POLMED Diagnostyka Śrem",
        "group": "POLMED Diagnostyka",
        "group_badge": "POLMED Diagnostyka",
        "city": "Śrem",
        "lat": 52.0887,
        "lon": 17.0151,
        "address": "Centrum Diagnostyki Obrazowej • Śrem",
        "phone": "+48 663 000 020",
        "hours": "Rejestracja centralna (NFZ i prywatnie)",
        "url": "https://polmeddiagnostyka.pl/",
        "url_label": "Strona POLMED Diagnostyka",
        "secondary_url": "https://polmed.pl/placowki/?typ=diagnostics",
        "secondary_label": "Lista placówek POLMED",
        "exams": ["MR"],
        "note": "Pracownia rezonansu magnetycznego (MRI). Dokładny adres i terminy na stronie placówki.",
    },
    {
        "id": "pd_warszawa",
        "name": "POLMED Diagnostyka Warszawa",
        "group": "POLMED Diagnostyka",
        "group_badge": "POLMED Diagnostyka",
        "city": "Warszawa",
        "lat": 52.2297,
        "lon": 21.0122,
        "address": "Centrum Diagnostyki Obrazowej • Warszawa",
        "phone": "+48 663 000 020",
        "hours": "Rejestracja centralna (NFZ i prywatnie)",
        "url": "https://polmeddiagnostyka.pl/",
        "url_label": "Strona POLMED Diagnostyka",
        "secondary_url": "https://polmed.pl/placowki/?typ=diagnostics",
        "secondary_label": "Lista placówek POLMED",
        "exams": ["MR"],
        "note": "Pracownia rezonansu magnetycznego (MRI) Grupy POLMED w Warszawie.",
    },
    # ============================================================
    # CENTRA MEDYCZNE POLMED (USG, BADANIA KRWI, MARKERY, GENETYKA)
    # ============================================================
    {
        "id": "cm_gdansk_grunwaldzka",
        "name": "Centrum Medyczne POLMED Gdańsk Grunwaldzka",
        "group": "Centrum Medyczne POLMED",
        "group_badge": "POLMED",
        "city": "Gdańsk",
        "lat": 54.3520,
        "lon": 18.6466,
        "address": "al. Grunwaldzka 82, 80-244 Gdańsk",
        "phone": "58 778 96 00",
        "hours": "Pon–Pt 07:00–20:00, Sob 08:00–14:00",
        "url": "https://polmed.pl/placowki/?typ=diagnostics",
        "url_label": "Strona placówek POLMED",
        "secondary_url": "",
        "secondary_label": "",
        "exams": ["USG", "BADANIA_KRWI", "MARKERY", "GENETYCZNE"],
        "note": "Badania laboratoryjne (krew, markery, badania genetyczne) oraz diagnostyka USG.",
    },
    {
        "id": "cm_gdansk_startowa",
        "name": "Centrum Medyczne POLMED Gdańsk Startowa",
        "group": "Centrum Medyczne POLMED",
        "group_badge": "POLMED • POZ (NFZ)",
        "city": "Gdańsk",
        "lat": 54.3520,
        "lon": 18.6466,
        "address": "Startowa 1, 80-461 Gdańsk",
        "phone": "58 769 37 60",
        "hours": "Pon–Pt 07:00–20:00",
        "url": "https://polmed.pl/placowki/?typ=diagnostics",
        "url_label": "Strona placówek POLMED",
        "secondary_url": "https://epolmed.pl/",
        "secondary_label": "ePOLMED / Deklaracja POZ",
        "exams": ["POZ", "USG", "BADANIA_KRWI", "MARKERY", "GENETYCZNE"],
        "note": "Usługi POZ w ramach NFZ (lekarz rodzinny, internista, pediatra, pielęgniarka i położna POZ, e-recepty, e-skierowania, szczepienia, badania z koszyka POZ) oraz badania laboratoryjne i USG.",
    },
    {
        "id": "cm_gdynia",
        "name": "Centrum Medyczne POLMED Gdynia",
        "group": "Centrum Medyczne POLMED",
        "group_badge": "POLMED",
        "city": "Gdynia",
        "lat": 54.5189,
        "lon": 18.5305,
        "address": "10 Lutego 11, 81-366 Gdynia",
        "phone": "58 770 28 20",
        "hours": "Pon–Pt 07:00–20:00",
        "url": "https://polmed.pl/placowki/?typ=diagnostics",
        "url_label": "Strona placówek POLMED",
        "secondary_url": "",
        "secondary_label": "",
        "exams": ["USG", "BADANIA_KRWI", "MARKERY", "GENETYCZNE"],
        "note": "Badania laboratoryjne (krew, markery, genetyczne) oraz diagnostyka USG.",
    },
    {
        "id": "cm_katowice",
        "name": "Centrum Medyczne POLMED Katowice",
        "group": "Centrum Medyczne POLMED",
        "group_badge": "POLMED • POZ (NFZ)",
        "city": "Katowice",
        "lat": 50.2649,
        "lon": 19.0238,
        "address": "Dąbrówki 10, 40-081 Katowice",
        "phone": "32 661 05 50",
        "hours": "Pon–Czw 07:30–20:00, Pt 07:30–19:00",
        "url": "https://polmed.pl/placowki/?typ=diagnostics",
        "url_label": "Strona placówek POLMED",
        "secondary_url": "https://epolmed.pl/",
        "secondary_label": "ePOLMED / Deklaracja POZ",
        "exams": ["POZ", "USG", "BADANIA_KRWI", "MARKERY", "GENETYCZNE"],
        "note": "Usługi POZ w ramach NFZ (lekarz rodzinny, internista, pediatra, pielęgniarka i położna POZ, e-recepty, e-skierowania, szczepienia, badania z koszyka POZ) oraz badania laboratoryjne i USG.",
    },
    {
        "id": "cm_krakow",
        "name": "Centrum Medyczne POLMED Kraków",
        "group": "Centrum Medyczne POLMED",
        "group_badge": "POLMED • POZ (NFZ)",
        "city": "Kraków",
        "lat": 50.0647,
        "lon": 19.9450,
        "address": "Lubicz 23A, 31-503 Kraków",
        "phone": "12 298 47 40",
        "hours": "Pon–Pt 07:30–20:00",
        "url": "https://polmed.pl/placowki/?typ=diagnostics",
        "url_label": "Strona placówek POLMED",
        "secondary_url": "https://epolmed.pl/",
        "secondary_label": "ePOLMED / Deklaracja POZ",
        "exams": ["POZ", "USG", "BADANIA_KRWI", "MARKERY", "GENETYCZNE"],
        "note": "Usługi POZ w ramach NFZ (lekarz rodzinny, internista, pediatra, pielęgniarka i położna POZ, e-recepty, e-skierowania, szczepienia, badania z koszyka POZ) oraz badania laboratoryjne i USG.",
    },
    {
        "id": "cm_olsztyn",
        "name": "Centrum Medyczne POLMED Olsztyn",
        "group": "Centrum Medyczne POLMED",
        "group_badge": "POLMED",
        "city": "Olsztyn",
        "lat": 53.7784,
        "lon": 20.4801,
        "address": "Wyszyńskiego 5B, 10-457 Olsztyn",
        "phone": "89 526 04 88",
        "hours": "Pon–Pt 07:30–19:00",
        "url": "https://polmed.pl/placowki/?typ=diagnostics",
        "url_label": "Strona placówek POLMED",
        "secondary_url": "",
        "secondary_label": "",
        "exams": ["USG", "BADANIA_KRWI", "MARKERY", "GENETYCZNE"],
        "note": "Badania laboratoryjne (krew, markery, genetyczne) oraz diagnostyka USG.",
    },
    {
        "id": "cm_poznan",
        "name": "Centrum Medyczne POLMED Poznań",
        "group": "Centrum Medyczne POLMED",
        "group_badge": "POLMED • POZ (NFZ)",
        "city": "Poznań",
        "lat": 52.4064,
        "lon": 16.9252,
        "address": "Górecka 1, 60-201 Poznań",
        "phone": "61 639 73 71",
        "hours": "Pon–Czw 07:30–20:00, Pt 07:30–19:00",
        "url": "https://polmed.pl/placowki/?typ=diagnostics",
        "url_label": "Strona placówek POLMED",
        "secondary_url": "https://epolmed.pl/",
        "secondary_label": "ePOLMED / Deklaracja POZ",
        "exams": ["POZ", "USG", "BADANIA_KRWI", "MARKERY", "GENETYCZNE"],
        "note": "Usługi POZ w ramach NFZ (lekarz rodzinny, internista, pediatra, pielęgniarka i położna POZ, e-recepty, e-skierowania, szczepienia, badania z koszyka POZ) oraz badania laboratoryjne i USG.",
    },
    {
        "id": "cm_slupsk",
        "name": "Centrum Medyczne POLMED Słupsk",
        "group": "Centrum Medyczne POLMED",
        "group_badge": "POLMED • POZ (NFZ)",
        "city": "Słupsk",
        "lat": 54.4641,
        "lon": 17.0285,
        "address": "Juliana Tuwima 32-33, 76-200 Słupsk",
        "phone": "58 771 98 80",
        "hours": "Pon–Pt 07:00–19:00",
        "url": "https://polmed.pl/placowki/?typ=diagnostics",
        "url_label": "Strona placówek POLMED",
        "secondary_url": "https://epolmed.pl/",
        "secondary_label": "ePOLMED / Deklaracja POZ",
        "exams": ["POZ", "USG", "BADANIA_KRWI", "MARKERY", "GENETYCZNE"],
        "note": "Usługi POZ w ramach NFZ (lekarz rodzinny, internista, pediatra, pielęgniarka i położna POZ, e-recepty, e-skierowania, szczepienia, badania z koszyka POZ) oraz badania laboratoryjne i USG.",
    },
    {
        "id": "cm_sosnowiec",
        "name": "Centrum Medyczne POLMED Sosnowiec",
        "group": "Centrum Medyczne POLMED",
        "group_badge": "POLMED",
        "city": "Sosnowiec",
        "lat": 50.2863,
        "lon": 19.1041,
        "address": "Modrzejowska 32 B, 41-200 Sosnowiec",
        "phone": "32 661 05 71",
        "hours": "Pon–Pt 07:30–19:00",
        "url": "https://polmed.pl/placowki/?typ=diagnostics",
        "url_label": "Strona placówek POLMED",
        "secondary_url": "",
        "secondary_label": "",
        "exams": ["USG", "BADANIA_KRWI", "MARKERY", "GENETYCZNE"],
        "note": "Badania laboratoryjne (krew, markery, genetyczne) oraz diagnostyka USG.",
    },
    {
        "id": "cm_starogard_kopernika",
        "name": "Centrum Medyczne POLMED Starogard Gdański",
        "group": "Centrum Medyczne POLMED",
        "group_badge": "POLMED • POZ (NFZ)",
        "city": "Starogard Gdański",
        "lat": 53.9675,
        "lon": 18.5262,
        "address": "os. Mikołaja Kopernika 21, 83-200 Starogard Gdański",
        "phone": "58 775 95 25",
        "hours": "Pon–Pt 07:00–19:00, Sob 07:00–09:00",
        "url": "https://polmed.pl/placowki/?typ=diagnostics",
        "url_label": "Strona placówek POLMED",
        "secondary_url": "https://epolmed.pl/",
        "secondary_label": "ePOLMED / Deklaracja POZ",
        "exams": ["POZ", "USG", "BADANIA_KRWI", "MARKERY", "GENETYCZNE"],
        "note": "Usługi POZ w ramach NFZ (lekarz rodzinny, internista, pediatra, pielęgniarka i położna POZ, e-recepty, e-skierowania, szczepienia, badania z koszyka POZ) oraz badania laboratoryjne i USG.",
    },
    {
        "id": "cm_starogard_hallera",
        "name": "Centrum Medyczne POLMED Starogard Hallera",
        "group": "Centrum Medyczne POLMED",
        "group_badge": "POLMED",
        "city": "Starogard Gdański",
        "lat": 53.9675,
        "lon": 18.5262,
        "address": "ul. Generała Józefa Hallera 19E, 83-200 Starogard Gdański",
        "phone": "58 560 18 11",
        "hours": "Pon–Pt 07:00–18:00",
        "url": "https://polmed.pl/placowki/?typ=diagnostics",
        "url_label": "Strona placówek POLMED",
        "secondary_url": "",
        "secondary_label": "",
        "exams": ["USG", "BADANIA_KRWI", "MARKERY", "GENETYCZNE"],
        "note": "Centrum Medyczne POLMED oraz POLMED Rehabilitacja.",
    },
    {
        "id": "cm_tczew",
        "name": "Centrum Medyczne POLMED Tczew",
        "group": "Centrum Medyczne POLMED",
        "group_badge": "POLMED",
        "city": "Tczew",
        "lat": 54.0924,
        "lon": 18.7779,
        "address": "ul. Pomorska 1, 83-110 Tczew",
        "phone": "58 771 97 70",
        "hours": "Pon–Pt 07:00–19:00",
        "url": "https://polmed.pl/placowki/?typ=diagnostics",
        "url_label": "Strona placówek POLMED",
        "secondary_url": "",
        "secondary_label": "",
        "exams": ["USG", "BADANIA_KRWI", "MARKERY", "GENETYCZNE"],
        "note": "Badania laboratoryjne (krew, markery, genetyczne) oraz diagnostyka USG.",
    },
    {
        "id": "cm_warszawa",
        "name": "Centra Medyczne POLMED Warszawa (5 placówek)",
        "group": "Centrum Medyczne POLMED",
        "group_badge": "POLMED",
        "city": "Warszawa",
        "lat": 52.2297,
        "lon": 21.0122,
        "address": "5 lokalizacji w Warszawie – wybór na stronie POLMED",
        "phone": "58 775 95 99",
        "hours": "Infolinia 24/7 (szczegóły godzin na stronie POLMED)",
        "url": "https://polmed.pl/placowki/?typ=diagnostics",
        "url_label": "Wybierz placówkę w Warszawie",
        "secondary_url": "",
        "secondary_label": "",
        "exams": ["USG", "BADANIA_KRWI", "MARKERY", "GENETYCZNE"],
        "note": "Badania laboratoryjne (krew, markery, genetyczne) oraz USG w 5 centrach medycznych POLMED w Warszawie.",
    },
    {
        "id": "cm_wroclaw",
        "name": "Centrum Medyczne POLMED Wrocław",
        "group": "Centrum Medyczne POLMED",
        "group_badge": "POLMED",
        "city": "Wrocław",
        "lat": 51.1079,
        "lon": 17.0385,
        "address": "Wrocław – szczegóły adresu na stronie POLMED",
        "phone": "58 775 95 99",
        "hours": "Infolinia 24/7 (szczegóły godzin na stronie POLMED)",
        "url": "https://polmed.pl/placowki/?typ=diagnostics",
        "url_label": "Strona placówek POLMED",
        "secondary_url": "",
        "secondary_label": "",
        "exams": ["USG", "BADANIA_KRWI", "MARKERY", "GENETYCZNE"],
        "note": "Badania laboratoryjne (krew, markery, genetyczne) oraz diagnostyka USG.",
    },
]

# ============================================================
# OFFLINE BAZA WSPÓŁRZĘDNYCH POLSKICH MIAST I MIEJSCOWOŚCI (WGS-84)
# Dla mniejszych wsi i miejscowości spoza listy działa dodatkowo geokoder online.
# ============================================================
_POLISH_CITIES_RAW = [
    # Miasta z bazy placówek
    ("Brodnica", 53.2597, 19.3961),
    ("Gdańsk", 54.3520, 18.6466),
    ("Gdynia", 54.5189, 18.5305),
    ("Giżycko", 54.0381, 21.7644),
    ("Głogów", 51.6636, 16.0845),
    ("Gorzów Wielkopolski", 52.7368, 15.2288),
    ("Katowice", 50.2649, 19.0238),
    ("Kraków", 50.0647, 19.9450),
    ("Legnica", 51.2070, 16.1553),
    ("Mława", 53.1125, 20.3849),
    ("Olsztyn", 53.7784, 20.4801),
    ("Płock", 52.5463, 19.7065),
    ("Poznań", 52.4064, 16.9252),
    ("Puławy", 51.4166, 21.9694),
    ("Radom", 51.4027, 21.1471),
    ("Słupsk", 54.4641, 17.0285),
    ("Sosnowiec", 50.2863, 19.1041),
    ("Stargard", 53.3365, 15.0504),
    ("Starogard Gdański", 53.9675, 18.5262),
    ("Śrem", 52.0887, 17.0151),
    ("Tczew", 54.0924, 18.7779),
    ("Warszawa", 52.2297, 21.0122),
    ("Wrocław", 51.1079, 17.0385),
    # Mazowsze i okolice Radomia
    ("Zakrzew", 51.4342, 21.0056),
    ("Gulin", 51.4547, 20.9964),
    ("Kozienice", 51.5853, 21.5494),
    ("Pionki", 51.4772, 21.4494),
    ("Szydłowiec", 51.2275, 20.8594),
    ("Przysucha", 51.3581, 20.6203),
    ("Białobrzegi", 51.6486, 20.9508),
    ("Zwoleń", 51.3561, 21.5853),
    ("Iłża", 51.1642, 21.2464),
    ("Lipsko", 51.1586, 21.6531),
    ("Warka", 51.7850, 21.1869),
    ("Grójec", 51.8656, 20.8675),
    ("Skaryszew", 51.3092, 21.2506),
    ("Jedlińsk", 51.5036, 21.1194),
    ("Przytyk", 51.4644, 20.9036),
    ("Wolanów", 51.3831, 20.9675),
    ("Kowala", 51.3414, 21.0764),
    ("Piaseczno", 52.0733, 21.0269),
    ("Pruszków", 52.1706, 20.8122),
    ("Grodzisk Mazowiecki", 52.1092, 20.6256),
    ("Żyrardów", 52.0489, 20.4461),
    ("Sochaczew", 52.2292, 20.2383),
    ("Otwock", 52.1058, 21.2614),
    ("Mińsk Mazowiecki", 52.1794, 21.5725),
    ("Wołomin", 52.3489, 21.2428),
    ("Legionowo", 52.4008, 20.9278),
    ("Nowy Dwór Mazowiecki", 52.4292, 20.7167),
    ("Siedlce", 52.1677, 22.2901),
    ("Garwolin", 51.8964, 21.6150),
    ("Ostrołęka", 53.0844, 21.5756),
    ("Ciechanów", 52.8819, 20.6106),
    ("Płońsk", 52.6231, 20.3753),
    ("Sierpc", 52.8528, 19.6681),
    ("Gostynin", 52.4294, 19.4619),
    ("Przasnysz", 53.0189, 20.8806),
    ("Pułtusk", 52.7042, 21.0847),
    ("Wyszków", 52.5928, 21.4583),
    ("Ostrów Mazowiecka", 52.8022, 21.8997),
    ("Sokołów Podlaski", 52.4067, 22.2464),
    ("Węgrów", 52.3994, 22.0164),
    ("Żuromin", 53.0664, 19.9089),
    ("Maków Mazowiecki", 52.8647, 21.1008),
    ("Błonie", 52.1961, 20.6186),
    ("Góra Kalwaria", 51.9767, 21.2147),
    ("Konstancin-Jeziorna", 52.0867, 21.1167),
    ("Marki", 52.3264, 21.1031),
    ("Ząbki", 52.2928, 21.1161),
    # Świętokrzyskie
    ("Kielce", 50.8661, 20.6286),
    ("Skarżysko-Kamienna", 51.1131, 20.8714),
    ("Starachowice", 51.0372, 21.0714),
    ("Ostrowiec Świętokrzyski", 50.9294, 21.3853),
    ("Końskie", 51.1917, 20.4061),
    ("Sandomierz", 50.6822, 21.7489),
    ("Staszów", 50.5608, 21.1667),
    ("Busko-Zdrój", 50.4706, 20.7189),
    ("Jędrzejów", 50.6394, 20.3044),
    ("Włoszczowa", 50.8542, 19.9669),
    ("Pińczów", 50.5206, 20.5264),
    ("Opatów", 50.8050, 21.4247),
    # Lubelskie
    ("Lublin", 51.2465, 22.5684),
    ("Dęblin", 51.5667, 21.8614),
    ("Ryki", 51.6256, 21.9325),
    ("Kraśnik", 50.9239, 22.2269),
    ("Zamość", 50.7231, 23.2519),
    ("Chełm", 51.1431, 23.4712),
    ("Biała Podlaska", 52.0324, 23.1165),
    ("Łuków", 51.9286, 22.3822),
    ("Świdnik", 51.2194, 22.6967),
    ("Lubartów", 51.4622, 22.6083),
    ("Biłgoraj", 50.5408, 22.7219),
    ("Tomaszów Lubelski", 50.4475, 23.4161),
    ("Hrubieszów", 50.8050, 23.8925),
    ("Krasnystaw", 50.9844, 23.1700),
    ("Łęczna", 51.3017, 22.8794),
    ("Opole Lubelskie", 51.1483, 21.9694),
    ("Janów Lubelski", 50.7069, 22.4106),
    ("Radzyń Podlaski", 51.7831, 22.6244),
    ("Parczew", 51.6378, 22.9036),
    ("Włodawa", 51.5472, 23.5486),
    ("Kazimierz Dolny", 51.3189, 21.9467),
    # Łódzkie
    ("Łódź", 51.7592, 19.4560),
    ("Piotrków Trybunalski", 51.4052, 19.7030),
    ("Pabianice", 51.6644, 19.3547),
    ("Tomaszów Mazowiecki", 51.5314, 20.0086),
    ("Bełchatów", 51.3689, 19.3567),
    ("Zgierz", 51.8550, 19.4061),
    ("Skierniewice", 51.9547, 20.1583),
    ("Radomsko", 51.0669, 19.4447),
    ("Kutno", 52.2306, 19.3642),
    ("Sieradz", 51.5956, 18.7303),
    ("Zduńska Wola", 51.5997, 18.9389),
    ("Łowicz", 52.1069, 19.9450),
    ("Wieluń", 51.2206, 18.5700),
    ("Opoczno", 51.3767, 20.2869),
    ("Rawa Mazowiecka", 51.7631, 20.2547),
    ("Łęczyca", 52.0592, 19.1986),
    ("Wieruszów", 51.2964, 18.1536),
    # Pomorskie
    ("Sopot", 54.4416, 18.5601),
    ("Wejherowo", 54.6056, 18.2356),
    ("Rumia", 54.5706, 18.3878),
    ("Reda", 54.6053, 18.3472),
    ("Pruszcz Gdański", 54.2622, 18.6361),
    ("Malbork", 54.0359, 19.0266),
    ("Kwidzyn", 53.7250, 18.9311),
    ("Chojnice", 53.6956, 17.5572),
    ("Kościerzyna", 54.1222, 17.9814),
    ("Kartuzy", 54.3342, 18.2006),
    ("Lębork", 54.5392, 17.7503),
    ("Bytów", 54.1706, 17.4911),
    ("Ustka", 54.5805, 16.8619),
    ("Puck", 54.7178, 18.4086),
    ("Człuchów", 53.6644, 17.3600),
    ("Sztum", 53.9225, 19.0339),
    ("Nowy Dwór Gdański", 54.2122, 19.1167),
    # Kujawsko-Pomorskie
    ("Bydgoszcz", 53.1235, 18.0084),
    ("Toruń", 53.0138, 18.5984),
    ("Włocławek", 52.6483, 19.0677),
    ("Grudziądz", 53.4837, 18.7536),
    ("Inowrocław", 52.7958, 18.2611),
    ("Świecie", 53.4094, 18.4475),
    ("Chełmno", 53.3489, 18.4256),
    ("Rypin", 53.0669, 19.4069),
    ("Golub-Dobrzyń", 53.1117, 19.0531),
    ("Lipno", 52.8453, 19.1794),
    ("Nakło nad Notecią", 53.1422, 17.6014),
    ("Żnin", 52.8497, 17.7197),
    ("Tuchola", 53.5878, 17.8592),
    ("Wąbrzeźno", 53.2806, 18.9478),
    ("Mogilno", 52.6583, 17.9506),
    # Warmińsko-Mazurskie
    ("Elbląg", 54.1522, 19.4088),
    ("Ełk", 53.8281, 22.3647),
    ("Iława", 53.5964, 19.5681),
    ("Ostróda", 53.6967, 19.9647),
    ("Kętrzyn", 54.0764, 21.3753),
    ("Szczytno", 53.5625, 20.9853),
    ("Bartoszyce", 54.2536, 20.8081),
    ("Mrągowo", 53.8644, 21.3050),
    ("Działdowo", 53.2375, 20.1792),
    ("Pisz", 53.6275, 21.8125),
    ("Braniewo", 54.3797, 19.8194),
    ("Lidzbark Warmiński", 54.1244, 20.5806),
    ("Nidzica", 53.3586, 20.4256),
    ("Olecko", 54.0347, 22.5056),
    ("Gołdap", 54.3061, 22.3036),
    ("Węgorzewo", 54.2147, 21.7375),
    ("Nowe Miasto Lubawskie", 53.4214, 19.5919),
    # Podlaskie
    ("Białystok", 53.1325, 23.1688),
    ("Suwałki", 54.1115, 22.9308),
    ("Łomża", 53.1781, 22.0590),
    ("Augustów", 53.8434, 22.9797),
    ("Bielsk Podlaski", 52.7681, 23.1922),
    ("Zambrów", 52.9856, 22.2436),
    ("Grajewo", 53.6472, 22.4553),
    ("Hajnówka", 52.7433, 23.5811),
    ("Sokółka", 53.4072, 23.5022),
    ("Siemiatycze", 52.4272, 22.8625),
    # Zachodniopomorskie
    ("Szczecin", 53.4285, 14.5528),
    ("Koszalin", 54.1944, 16.1722),
    ("Kołobrzeg", 54.1759, 15.5833),
    ("Świnoujście", 53.9105, 14.2471),
    ("Szczecinek", 53.7078, 16.6994),
    ("Police", 53.5522, 14.5714),
    ("Wałcz", 53.2778, 16.4711),
    ("Białogard", 54.0069, 15.9875),
    ("Goleniów", 53.5639, 14.8286),
    ("Gryfino", 53.2525, 14.4883),
    ("Gryfice", 53.9144, 15.1986),
    ("Nowogard", 53.6694, 15.1156),
    ("Choszczno", 53.1683, 15.4200),
    ("Barlinek", 52.9942, 15.2178),
    ("Myślibórz", 52.9247, 14.8669),
    ("Pyrzyce", 53.1444, 14.8925),
    ("Drawsko Pomorskie", 53.5306, 15.8094),
    ("Świdwin", 53.7747, 15.7764),
    ("Sławno", 54.3625, 16.6786),
    ("Darłowo", 54.4211, 16.4106),
    # Lubuskie
    ("Zielona Góra", 51.9356, 15.5062),
    ("Nowa Sól", 51.8036, 15.7172),
    ("Żary", 51.6422, 15.1372),
    ("Żagań", 51.6175, 15.3147),
    ("Świebodzin", 52.2472, 15.5336),
    ("Międzyrzecz", 52.4447, 15.5781),
    ("Kostrzyn nad Odrą", 52.5881, 14.6497),
    ("Sulechów", 52.0833, 15.6214),
    ("Słubice", 52.3497, 14.5608),
    ("Gubin", 51.9497, 14.7283),
    ("Wschowa", 51.8064, 16.3164),
    ("Strzelce Krajeńskie", 52.8758, 15.5333),
    ("Sulęcin", 52.4439, 15.1156),
    # Wielkopolskie
    ("Kalisz", 51.7611, 18.0910),
    ("Konin", 52.2234, 18.2512),
    ("Piła", 53.1511, 16.7378),
    ("Ostrów Wielkopolski", 51.6550, 17.8069),
    ("Gniezno", 52.5349, 17.5826),
    ("Leszno", 51.8403, 16.5749),
    ("Luboń", 52.3458, 16.8764),
    ("Swarzędz", 52.4114, 17.0789),
    ("Września", 52.3250, 17.5653),
    ("Krotoszyn", 51.6986, 17.4369),
    ("Jarocin", 51.9728, 17.5025),
    ("Turek", 52.0156, 18.5006),
    ("Wągrowiec", 52.8086, 17.1997),
    ("Kościan", 52.0883, 16.6486),
    ("Koło", 52.2003, 18.6386),
    ("Środa Wielkopolska", 52.2286, 17.2756),
    ("Rawicz", 51.6089, 16.8575),
    ("Gostyń", 51.8831, 17.0122),
    ("Szamotuły", 52.6122, 16.5781),
    ("Chodzież", 52.9906, 16.9153),
    ("Złotów", 53.3628, 17.0414),
    ("Oborniki", 52.6483, 16.8147),
    ("Pleszew", 51.8972, 17.7856),
    ("Nowy Tomyśl", 52.3189, 16.1408),
    ("Kępno", 51.2786, 17.9892),
    ("Wolsztyn", 52.1156, 16.1156),
    ("Ostrzeszów", 51.4267, 17.9261),
    ("Słupca", 52.2886, 17.8714),
    # Dolnośląskie
    ("Wałbrzych", 50.7714, 16.2843),
    ("Jelenia Góra", 50.9044, 15.7194),
    ("Lubin", 51.3976, 16.2015),
    ("Świdnica", 50.8438, 16.4886),
    ("Bolesławiec", 51.2633, 15.5656),
    ("Oleśnica", 51.2111, 17.3836),
    ("Dzierżoniów", 50.7281, 16.6511),
    ("Oława", 50.9453, 17.2925),
    ("Zgorzelec", 51.1494, 15.0083),
    ("Bielawa", 50.6908, 16.6231),
    ("Kłodzko", 50.4347, 16.6531),
    ("Jawor", 51.0519, 16.1917),
    ("Świebodzice", 50.8597, 16.3281),
    ("Polkowice", 51.5003, 16.0711),
    ("Nowa Ruda", 50.5800, 16.5011),
    ("Lubań", 51.1203, 15.2878),
    ("Kamienna Góra", 50.7836, 16.0308),
    ("Złotoryja", 51.1264, 15.9197),
    ("Trzebnica", 51.3094, 17.0633),
    ("Wołów", 51.3375, 16.6439),
    ("Milicz", 51.5289, 17.2714),
    ("Strzelin", 50.7811, 17.0669),
    ("Ząbkowice Śląskie", 50.5897, 16.8125),
    # Opolskie
    ("Opole", 50.6751, 17.9213),
    ("Kędzierzyn-Koźle", 50.3497, 18.2261),
    ("Nysa", 50.4736, 17.3344),
    ("Brzeg", 50.8608, 17.4675),
    ("Kluczbork", 50.9728, 18.2186),
    ("Prudnik", 50.3208, 17.5794),
    ("Strzelce Opolskie", 50.5117, 18.3011),
    ("Namysłów", 51.0764, 17.7219),
    ("Krapkowice", 50.4753, 17.9656),
    # Śląskie
    ("Częstochowa", 50.8118, 19.1203),
    ("Gliwice", 50.2945, 18.6714),
    ("Zabrze", 50.3249, 18.7857),
    ("Bielsko-Biała", 49.8224, 19.0444),
    ("Bytom", 50.3484, 18.9157),
    ("Rybnik", 50.0971, 18.5463),
    ("Ruda Śląska", 50.2558, 18.8556),
    ("Tychy", 50.1372, 18.9664),
    ("Dąbrowa Górnicza", 50.3217, 19.1949),
    ("Chorzów", 50.2975, 18.9546),
    ("Jaworzno", 50.2053, 19.2749),
    ("Jastrzębie-Zdrój", 49.9481, 18.5989),
    ("Mysłowice", 50.2080, 19.1661),
    ("Siemianowice Śląskie", 50.3272, 19.0292),
    ("Żory", 50.0453, 18.6944),
    ("Tarnowskie Góry", 50.4442, 18.8558),
    ("Będzin", 50.3239, 19.1292),
    ("Piekary Śląskie", 50.3833, 18.9478),
    ("Racibórz", 50.0919, 18.2194),
    ("Zawiercie", 50.4878, 19.4167),
    ("Świętochłowice", 50.2922, 18.9178),
    ("Wodzisław Śląski", 50.0022, 18.4631),
    ("Mikołów", 50.1725, 18.9039),
    ("Knurów", 50.2225, 18.6708),
    ("Cieszyn", 49.7489, 18.6331),
    ("Czechowice-Dziedzice", 49.9136, 19.0044),
    ("Pszczyna", 49.9781, 18.9417),
    ("Żywiec", 49.6853, 19.1922),
    ("Myszków", 50.5764, 19.3264),
    ("Lubliniec", 50.6686, 18.6836),
    # Małopolskie
    ("Tarnów", 50.0121, 20.9858),
    ("Nowy Sącz", 49.6250, 20.6970),
    ("Oświęcim", 50.0344, 19.2104),
    ("Chrzanów", 50.1356, 19.4019),
    ("Olkusz", 50.2792, 19.5597),
    ("Nowy Targ", 49.4778, 20.0322),
    ("Bochnia", 49.9692, 20.4303),
    ("Gorlice", 49.6553, 21.1597),
    ("Zakopane", 49.2992, 19.9496),
    ("Skawina", 49.9753, 19.8286),
    ("Wieliczka", 49.9871, 20.0648),
    ("Andrychów", 49.8550, 19.3414),
    ("Trzebinia", 50.1597, 19.4706),
    ("Wadowice", 49.8831, 19.4936),
    ("Kęty", 49.8831, 19.2225),
    ("Myślenice", 49.8333, 19.9408),
    ("Brzesko", 49.9692, 20.6061),
    ("Limanowa", 49.7019, 20.4236),
    ("Miechów", 50.3578, 20.0325),
    ("Proszowice", 50.1931, 20.2886),
    ("Sucha Beskidzka", 49.7406, 19.5944),
    ("Dąbrowa Tarnowska", 50.1744, 20.9869),
    # Podkarpackie
    ("Rzeszów", 50.0412, 21.9991),
    ("Przemyśl", 49.7839, 22.7678),
    ("Stalowa Wola", 50.5826, 22.0536),
    ("Mielec", 50.2872, 21.4239),
    ("Tarnobrzeg", 50.5730, 21.6794),
    ("Krosno", 49.6887, 21.7706),
    ("Dębica", 50.0517, 21.4117),
    ("Jarosław", 50.0161, 22.6778),
    ("Sanok", 49.5557, 22.2056),
    ("Jasło", 49.7450, 21.4725),
    ("Łańcut", 50.0686, 22.2292),
    ("Ropczyce", 50.0522, 21.6089),
    ("Przeworsk", 50.0589, 22.4942),
    ("Nisko", 50.5206, 22.1389),
    ("Leżajsk", 50.2614, 22.4192),
    ("Lubaczów", 50.1592, 23.1217),
    ("Kolbuszowa", 50.2442, 21.7764),
    ("Brzozów", 49.6956, 22.0192),
    ("Ustrzyki Dolne", 49.4306, 22.5936),
]


def _normalize_text(value: str) -> str:
    """Usuwa polskie znaki diakrytyczne (w tym ł/Ł) i normalizuje wielkość liter do wyszukiwania."""
    cleaned = (value or "").strip().lower().replace("ł", "l")
    return "".join(
        ch for ch in unicodedata.normalize("NFKD", cleaned) if not unicodedata.combining(ch)
    )


POLISH_CITY_COORDS = {
    _normalize_text(name): (name, lat, lon)
    for name, lat, lon in _POLISH_CITIES_RAW
}


def haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Oblicza przybliżoną odległość w linii prostej między dwoma punktami na Ziemi (w km)."""
    r = 6371.0
    p1 = math.radians(lat1)
    p2 = math.radians(lat2)
    dp = math.radians(lat2 - lat1)
    dl = math.radians(lon2 - lon1)
    a = math.sin(dp / 2.0) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2.0) ** 2
    return 2.0 * r * math.asin(min(1.0, math.sqrt(a)))


@lru_cache(maxsize=256)
def _geocode_polish_city_online(query_norm: str, raw_query: str) -> tuple[str, float, float] | None:
    """Awaryjny geokoder online (dla mniejszych wsi i miasteczek w Polsce spoza słownika offline)."""
    if len(query_norm) < 2:
        return None

    # 1. Open-Meteo Geocoding API (bez klucza, szybkie, po polsku)
    try:
        params = urllib.parse.urlencode({
            "name": raw_query,
            "count": 10,
            "language": "pl",
            "format": "json",
        })
        url = f"https://geocoding-api.open-meteo.com/v1/search?{params}"
        req = urllib.request.Request(url, headers={"User-Agent": "DIAGNOPLAN-PatientGuide/1.0"})
        with urllib.request.urlopen(req, timeout=3.0) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
        pl_results = [
            item for item in payload.get("results", [])
            if str(item.get("country_code", "")).upper() == "PL"
            and item.get("latitude") is not None
            and item.get("longitude") is not None
        ]
        if pl_results:
            exact = [
                item for item in pl_results
                if _normalize_text(item.get("name", "")) == query_norm
            ]
            chosen = max(exact or pl_results, key=lambda x: x.get("population") or 0)
            return (
                str(chosen.get("name") or raw_query),
                float(chosen["latitude"]),
                float(chosen["longitude"]),
            )
    except Exception:
        pass

    # 2. Nominatim OpenStreetMap (fallback dla bardzo małych miejscowości)
    try:
        params = urllib.parse.urlencode({
            "q": f"{raw_query}, Polska",
            "format": "json",
            "limit": 3,
            "countrycodes": "pl",
        })
        url = f"https://nominatim.openstreetmap.org/search?{params}"
        req = urllib.request.Request(
            url,
            headers={
                "User-Agent": "DIAGNOPLAN-PatientGuide/1.0 (https://diagnoplan.streamlit.app)",
                "Accept-Language": "pl",
            },
        )
        with urllib.request.urlopen(req, timeout=3.0) as resp:
            items = json.loads(resp.read().decode("utf-8"))
        if isinstance(items, list) and items:
            first = items[0]
            if first.get("lat") is not None and first.get("lon") is not None:
                disp = str(first.get("name") or raw_query)
                return (disp, float(first["lat"]), float(first["lon"]))
    except Exception:
        pass

    return None


def geocode_polish_city(city_query: str) -> tuple[str, float, float] | None:
    """Rozpoznaje polską miejscowość i zwraca (kanoniczna_nazwa, lat, lon)."""
    raw = (city_query or "").strip()
    q = _normalize_text(raw)
    if len(q) < 2:
        return None

    # 1. Dokładne dopasowanie w bazie offline
    if q in POLISH_CITY_COORDS:
        return POLISH_CITY_COORDS[q]

    # 2. Dopasowanie po początku nazwy w bazie offline (np. "gorzow" -> "Gorzów Wielkopolski", "skarzysko" -> "Skarżysko-Kamienna")
    if len(q) >= 4:
        prefix_hits = [
            val for key, val in POLISH_CITY_COORDS.items()
            if key.startswith(q)
        ]
        if len(prefix_hits) == 1:
            return prefix_hits[0]

    # 3. Fallback online (Open-Meteo / Nominatim) dla mniejszych miejscowości i wsi
    return _geocode_polish_city_online(q, raw)


def get_available_cities(exam_key: str | None = None) -> list[str]:
    """Zwraca posortowaną alfabetycznie listę miejscowości (opcjonalnie dla konkretnego badania)."""
    cities = set()
    for fac in FACILITIES:
        if exam_key and exam_key not in fac["exams"]:
            continue
        cities.add(fac["city"])
    return sorted(cities, key=lambda c: _normalize_text(c))


def search_facilities(city_query: str = "", exam_key: str | None = None) -> list[dict]:
    """
    Wyszukuje placówki po miejscowości (bez wrażliwości na polskie znaki) oraz opcjonalnie po rodzaju badania.
    Preferuje dopasowanie początku nazwy miasta (np. „Gdańsk” nie miesza się ze „Starogardem Gdańskim”),
    a dopiero w razie braku takich trafień szuka w pełnej nazwie i adresie placówki.
    """
    q = _normalize_text(city_query)
    pool = [fac for fac in FACILITIES if not exam_key or exam_key in fac["exams"]]

    if q:
        prefix_matches = [fac for fac in pool if _normalize_text(fac["city"]).startswith(q)]
        if prefix_matches:
            results = prefix_matches
        else:
            results = [
                fac
                for fac in pool
                if q in _normalize_text(f"{fac['city']} {fac['name']} {fac['address']}")
            ]
    else:
        results = pool

    group_order = {
        "Radomskie Centrum Onkologii": 0,
        "Radomskie Centrum Rodziny": 0,
        "POLMED Diagnostyka": 1,
        "Centrum Medyczne POLMED": 2,
    }
    return sorted(
        results,
        key=lambda f: (_normalize_text(f["city"]), group_order.get(f["group"], 9), _normalize_text(f["name"])),
    )


def find_nearest_facilities(
    city_query: str,
    exam_key: str | None = None,
    max_cities: int = 3,
) -> dict:
    """
    Gdy wpisanej miejscowości nie ma w bazie placówek, rozpoznaje jej położenie
    i wskazuje najbliższe placówki (opcjonalnie wykonujące konkretne badanie) wraz z odległością w km.
    """
    pool = [fac for fac in FACILITIES if not exam_key or exam_key in fac["exams"]]
    if not pool:
        return {"resolved_city": None, "nearest_primary": [], "nearest_other": []}

    geo = geocode_polish_city(city_query)
    if not geo:
        return {"resolved_city": None, "nearest_primary": [], "nearest_other": []}

    resolved_name, lat, lon = geo
    group_order = {
        "Radomskie Centrum Onkologii": 0,
        "Radomskie Centrum Rodziny": 0,
        "POLMED Diagnostyka": 1,
        "Centrum Medyczne POLMED": 2,
    }

    scored = []
    for fac in pool:
        dist = haversine_km(lat, lon, fac["lat"], fac["lon"])
        enriched = dict(fac)
        enriched["distance_km"] = int(round(dist))
        scored.append((dist, group_order.get(fac["group"], 9), _normalize_text(fac["name"]), enriched))

    scored.sort(key=lambda item: (round(item[0], 1), item[1], item[2]))

    # Najbliższe miasto (wszystkie pasujące placówki z najbliższego miasta)
    closest_city = scored[0][3]["city"]
    nearest_primary = [item[3] for item in scored if item[3]["city"] == closest_city]

    # Dodatkowe 1–2 kolejne najbliższe miasta jako alternatywa
    nearest_other = []
    seen_cities = {closest_city}
    for _, _, _, fac_item in scored:
        c = fac_item["city"]
        if c in seen_cities:
            continue
        if len(seen_cities) >= max_cities:
            break
        seen_cities.add(c)
        nearest_other.append(fac_item)

    return {
        "resolved_city": resolved_name,
        "nearest_primary": nearest_primary,
        "nearest_other": nearest_other,
    }


@lru_cache(maxsize=128)
def _reverse_geocode_coords_online(lat_round: float, lon_round: float) -> str | None:
    """Odczytuje nazwę miejscowości w Polsce dla podanych współrzędnych (Nominatim fallback)."""
    try:
        params = urllib.parse.urlencode({
            "lat": f"{lat_round:.4f}",
            "lon": f"{lon_round:.4f}",
            "format": "json",
            "zoom": 10,
            "accept-language": "pl",
        })
        url = f"https://nominatim.openstreetmap.org/reverse?{params}"
        req = urllib.request.Request(
            url,
            headers={
                "User-Agent": "DIAGNOPLAN-PatientGuide/1.0 (https://diagnoplan.streamlit.app)",
                "Accept-Language": "pl",
            },
        )
        with urllib.request.urlopen(req, timeout=2.5) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
        addr = payload.get("address") or {}
        if str(addr.get("country_code", "")).lower() not in ("", "pl"):
            return None
        for field in ("city", "town", "village", "municipality", "county"):
            if addr.get(field):
                return str(addr[field]).strip()
    except Exception:
        pass
    return None


def resolve_city_from_coords(lat: float, lon: float, hint_city: str = "") -> str:
    """
    Wyznacza czytelną nazwę miejscowości dla współrzędnych (lat, lon):
    1. Jeśli najbliższe miasto z bazy offline jest <= 10 km, zwraca je od razu.
    2. Jeśli podano sensowną podpowiedź nazwy (np. z IP), sprawdza ją lub używa.
    3. Dla większych odległości próbuje odczytu online (Nominatim), a w trybie offline zwraca „okolice [miasto]”.
    """
    best_name = ""
    best_dist = 1e9
    for name, c_lat, c_lon in _POLISH_CITIES_RAW:
        d = haversine_km(lat, lon, c_lat, c_lon)
        if d < best_dist:
            best_dist = d
            best_name = name

    if best_dist <= 10.0 and best_name:
        return best_name

    clean_hint = (hint_city or "").strip()
    if clean_hint:
        # Sprawdź czy podpowiedź z IP jest rozpoznawana w naszej bazie (dla polskich znaków, np. Warsaw -> Warszawa)
        alias_map = {
            "warsaw": "Warszawa",
            "cracow": "Kraków",
            "krakow": "Kraków",
            "gdansk": "Gdańsk",
            "wroclaw": "Wrocław",
            "poznan": "Poznań",
            "lodz": "Łódź",
            "plock": "Płock",
            "pulawy": "Puławy",
            "glogow": "Głogów",
            "gorzow wielkopolski": "Gorzów Wielkopolski",
            "mlawa": "Mława",
            "gizycko": "Giżycko",
            "srem": "Śrem",
            "slupsk": "Słupsk",
            "starogard gdanski": "Starogard Gdański",
            "rzeszow": "Rzeszów",
            "bialystok": "Białystok",
            "torun": "Toruń",
        }
        norm_hint = _normalize_text(clean_hint)
        if norm_hint in alias_map:
            return alias_map[norm_hint]
        if norm_hint in POLISH_CITY_COORDS:
            return POLISH_CITY_COORDS[norm_hint][0]
        return clean_hint

    online_name = _reverse_geocode_coords_online(round(lat, 3), round(lon, 3))
    if online_name:
        return online_name

    if best_name:
        return f"okolice: {best_name}"
    return "Twoja lokalizacja"


def find_nearest_facilities_by_coords(
    lat: float,
    lon: float,
    exam_key: str | None = None,
    location_label: str = "",
    max_cities: int = 3,
) -> dict:
    """
    Wyznacza najbliższe placówki na podstawie dokładnych lub przybliżonych współrzędnych (GPS / IP).
    """
    pool = [fac for fac in FACILITIES if not exam_key or exam_key in fac["exams"]]
    if not pool:
        return {
            "resolved_city": location_label or None,
            "nearest_primary": [],
            "nearest_other": [],
            "in_city": False,
        }

    resolved_name = resolve_city_from_coords(lat, lon, hint_city=location_label)
    group_order = {
        "Radomskie Centrum Onkologii": 0,
        "Radomskie Centrum Rodziny": 0,
        "POLMED Diagnostyka": 1,
        "Centrum Medyczne POLMED": 2,
    }

    scored = []
    for fac in pool:
        dist = haversine_km(lat, lon, fac["lat"], fac["lon"])
        enriched = dict(fac)
        enriched["distance_km"] = int(round(dist))
        scored.append((dist, group_order.get(fac["group"], 9), _normalize_text(fac["name"]), enriched))

    scored.sort(key=lambda item: (round(item[0], 1), item[1], item[2]))

    closest_dist = scored[0][0]
    closest_city = scored[0][3]["city"]
    nearest_primary = [item[3] for item in scored if item[3]["city"] == closest_city]

    nearest_other = []
    seen_cities = {closest_city}
    for _, _, _, fac_item in scored:
        c = fac_item["city"]
        if c in seen_cities:
            continue
        if len(seen_cities) >= max_cities:
            break
        seen_cities.add(c)
        nearest_other.append(fac_item)

    return {
        "resolved_city": resolved_name,
        "nearest_primary": nearest_primary,
        "nearest_other": nearest_other,
        "in_city": closest_dist <= 12.0,
    }
