import re
import unicodedata
import uuid
from datetime import date, datetime, timedelta
from baza_badan import EXAMS

REQUIRED_ENTRY_KEYS = {"id", "exam_key", "exam_name", "exam_short", "variant", "date", "time", "reminder_time"}


def sanitize_exams_list(data: object) -> list[dict]:
    """Waliduje listę badań wczytaną z pamięci lokalnej urządzenia (localStorage)."""
    if not isinstance(data, list):
        return []
    valid: list[dict] = []
    for item in data:
        if not isinstance(item, dict) or not REQUIRED_ENTRY_KEYS.issubset(item.keys()):
            continue
        clean_checklist = []
        raw_chk = item.get("checklist", [])
        if isinstance(raw_chk, list):
            for c in raw_chk:
                if isinstance(c, dict) and "text" in c:
                    clean_checklist.append({"text": str(c["text"]), "done": bool(c.get("done", False))})
        clean_item = {
            "id": str(item["id"]),
            "exam_key": str(item["exam_key"]),
            "exam_name": str(item["exam_name"]),
            "exam_short": str(item["exam_short"]),
            "icon": str(item.get("icon", "🩺")),
            "variant": str(item["variant"]),
            "date": str(item["date"]),
            "time": str(item["time"]),
            "reminder_time": str(item["reminder_time"]),
            "clinic": str(item.get("clinic", "")),
            "notes": str(item.get("notes", "")),
            "checklist": clean_checklist,
        }
        try:
            datetime.strptime(clean_item["date"], "%Y-%m-%d")
            datetime.strptime(clean_item["time"], "%H:%M")
            datetime.strptime(clean_item["reminder_time"], "%H:%M")
        except ValueError:
            continue
        valid.append(clean_item)
    return sort_exams_by_date(valid)


def days_until(date_str: str) -> int:
    target = datetime.strptime(date_str, "%Y-%m-%d").date()
    return (target - date.today()).days


def sort_exams_by_date(saved_exams: list[dict]) -> list[dict]:
    """
    Sortuje zapisane badania chronologicznie:
    - nadchodzące (od dziś w przód): od najbliższego terminu (data + godzina) do najpóźniejszego,
    - zakończone (z przeszłości): poniżej nadchodzących, od ostatnio zakończonego.
    """
    upcoming = [e for e in saved_exams if days_until(e["date"]) >= 0]
    past = [e for e in saved_exams if days_until(e["date"]) < 0]
    upcoming_sorted = sorted(upcoming, key=lambda x: (x["date"], x["time"]))
    past_sorted = sorted(past, key=lambda x: (x["date"], x["time"]), reverse=True)
    return upcoming_sorted + past_sorted


def get_upcoming_exams(saved_exams: list[dict]) -> list[dict]:
    upcoming = [e for e in saved_exams if days_until(e["date"]) >= 0]
    return sorted(upcoming, key=lambda x: (x["date"], x["time"]))


def get_daily_message(exam_key: str, variant_name: str, days_left: int) -> tuple[str, bool]:
    exam = EXAMS.get(exam_key, {})
    variant = exam.get("variants", {}).get(variant_name, {})
    milestones = variant.get("milestones", {})

    if days_left in milestones:
        return milestones[days_left], True
    if days_left < 0:
        return "Termin badania już minął.", False
    if days_left == 0:
        return "Dziś dzień badania! Sprawdź listę rzeczy do zabrania i dokumentację.", True
    if days_left == 1:
        return "Jutro badanie! Sprawdź ostatnie zalecenia w zakładce przygotowania.", True
    return (
        f"Do badania pozostało {days_left} dni. Zajrzyj na checklistę i sprawdź, czy wszystko gotowe.",
        False,
    )


def safe_ics_filename(exam_short: str, exam_date: str) -> str:
    normalized = unicodedata.normalize("NFKD", exam_short).encode("ascii", "ignore").decode("ascii")
    slug = re.sub(r"[^a-zA-Z0-9]+", "_", normalized).strip("_").lower() or "badanie"
    return f"diagnoplan_{slug}_{exam_date}.ics"


def _escape_ics(text: str) -> str:
    return (
        text.replace("\\", "\\\\")
        .replace(";", "\\;")
        .replace(",", "\\,")
        .replace("\r\n", "\\n")
        .replace("\n", "\\n")
    )


def build_ics_calendar(entry: dict) -> str:
    """Generuje plik .ics z terminem badania oraz serią codziennych powiadomień."""
    exam_dt = datetime.strptime(f"{entry['date']} {entry['time']}", "%Y-%m-%d %H:%M")
    rem_t = datetime.strptime(entry["reminder_time"], "%H:%M").time()
    now_stamp = datetime.now().strftime("%Y%m%dT%H%M%S")

    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//DIAGNOPLAN by Pruszynski 2027//PL",
        "CALSCALE:GREGORIAN",
    ]

    end_dt = exam_dt + timedelta(hours=1)
    desc_parts = [f"Badanie: {entry['exam_name']} ({entry['variant']})"]
    if entry.get("clinic"):
        desc_parts.append(f"Pracownia: {entry['clinic']}")
    if entry.get("notes"):
        desc_parts.append(f"Notatki: {entry['notes']}")
    desc = _escape_ics("\n".join(desc_parts))

    lines += [
        "BEGIN:VEVENT",
        f"UID:{uuid.uuid4()}@diagnoplan",
        f"DTSTAMP:{now_stamp}",
        f"DTSTART:{exam_dt.strftime('%Y%m%dT%H%M%S')}",
        f"DTEND:{end_dt.strftime('%Y%m%dT%H%M%S')}",
        f"SUMMARY:{_escape_ics(entry['exam_short'] + ' – ' + entry['variant'])}",
        f"DESCRIPTION:{desc}",
        "BEGIN:VALARM",
        "TRIGGER:-PT3H",
        "ACTION:DISPLAY",
        f"DESCRIPTION:{_escape_ics('Za 3 godziny badanie: ' + entry['exam_name'])}",
        "END:VALARM",
        "END:VEVENT",
    ]

    today = date.today()
    start_day = max(today, exam_dt.date() - timedelta(days=30))
    cur = start_day
    while cur <= exam_dt.date():
        d_left = (exam_dt.date() - cur).days
        msg, _ = get_daily_message(entry["exam_key"], entry["variant"], d_left)
        rem_dt = datetime.combine(cur, rem_t)
        rem_end = rem_dt + timedelta(minutes=15)

        if d_left == 0:
            title = f"DIAGNOPLAN: Dziś {entry['exam_short']}!"
        elif d_left == 1:
            title = f"DIAGNOPLAN: Jutro {entry['exam_short']}!"
        else:
            title = f"DIAGNOPLAN: Za {d_left} dni {entry['exam_short']}"

        lines += [
            "BEGIN:VEVENT",
            f"UID:{uuid.uuid4()}@diagnoplan",
            f"DTSTAMP:{now_stamp}",
            f"DTSTART:{rem_dt.strftime('%Y%m%dT%H%M%S')}",
            f"DTEND:{rem_end.strftime('%Y%m%dT%H%M%S')}",
            f"SUMMARY:{_escape_ics(title)}",
            f"DESCRIPTION:{_escape_ics(msg)}",
            "BEGIN:VALARM",
            "TRIGGER:PT0M",
            "ACTION:DISPLAY",
            f"DESCRIPTION:{_escape_ics(msg)}",
            "END:VALARM",
            "END:VEVENT",
        ]
        cur += timedelta(days=1)

    lines.append("END:VCALENDAR")
    return "\r\n".join(lines)


# ============================================================
# PROFIL CZASOWY I KLINICZNY KAŻDEGO BADANIA (16 KATEGORII / 36 WARIANTÓW)
# ============================================================

def get_exam_schedule_profile(exam_key: str, variant: str) -> dict:
    """Zwraca parametry czasowe i kliniczne badania wykorzystywane do wykrywania kolizji terminów."""
    v = (variant or "").lower()
    profile = {
        "duration_min": 30,
        "contrast": None,          # None | "iodine" | "gadolinium"
        "isotope": False,          # PET-CT / Scyntygrafia
        "sedation": False,         # znieczulenie dożylne
        "fasting": False,          # wymaga bycia na czczo
        "eat_before": False,       # zalecany posiłek przed badaniem (nie na czczo!)
        "blood_draw": False,       # pobranie krwi żylnej
        "ogtt": False,             # krzywa cukrowa / insulinowa (2-3 h siedzenia)
        "bowel_prep": False,       # przygotowanie przeczyszczające jelita
        "invasive": False,         # biopsja
        "breast_imaging": False,   # mammografia / CESM / USG piersi
        "breast_biopsy": False,    # biopsja piersi
        "sleep_deprivation": False,# EEG po deprywacji snu
        "thyroid_scint": False,    # scyntygrafia mogąca dotyczyć tarczycy
        "pet_fdg": False,          # PET 18F-FDG
        "endoscopy": False,        # kolonoskopia / gastroskopia
    }

    if exam_key == "TK":
        if "z kontrastem" in v:
            profile.update({"duration_min": 60, "contrast": "iodine", "fasting": True})
        else:
            profile.update({"duration_min": 30})
    elif exam_key == "MR":
        if "z kontrastem" in v:
            profile.update({"duration_min": 75, "contrast": "gadolinium", "fasting": True})
        else:
            profile.update({"duration_min": 45})
    elif exam_key == "PET":
        profile.update({
            "duration_min": 180,
            "isotope": True,
            "fasting": True,
            "pet_fdg": "fdg" in v,
        })
    elif exam_key == "SCYNTYGRAFIA":
        if "kości" in v:
            profile.update({"duration_min": 240, "isotope": True})
        else:
            profile.update({"duration_min": 150, "isotope": True, "thyroid_scint": True})
    elif exam_key == "RTG":
        if "lędźwiowy" in v or "brzuszna" in v or "miednica" in v:
            profile.update({"duration_min": 30, "fasting": True})
        else:
            profile.update({"duration_min": 20})
    elif exam_key == "USG":
        if "brzuszna" in v or "moczowy" in v:
            profile.update({"duration_min": 30, "fasting": True})
        else:
            profile.update({"duration_min": 30, "breast_imaging": "piersi" in v})
    elif exam_key == "MAMMOGRAFIA":
        profile.update({"duration_min": 30, "breast_imaging": True})
    elif exam_key == "MAMMOGRAFIA_CESM":
        profile.update({
            "duration_min": 60,
            "contrast": "iodine",
            "fasting": True,
            "breast_imaging": True,
        })
    elif exam_key == "BIOPSJA":
        if "tarczycy" in v:
            profile.update({"duration_min": 45, "invasive": True, "eat_before": True})
        elif "z kontrastem" in v or "cem" in v:
            profile.update({
                "duration_min": 90,
                "contrast": "iodine",
                "fasting": True,
                "invasive": True,
                "breast_biopsy": True,
            })
        else:
            profile.update({
                "duration_min": 60,
                "invasive": True,
                "eat_before": True,
                "breast_biopsy": True,
            })
    elif exam_key == "KOLONOSKOPIA":
        is_sed = "w znieczuleniu" in v or "sedacja" in v
        profile.update({
            "duration_min": 150 if is_sed else 60,
            "sedation": is_sed,
            "fasting": True,
            "bowel_prep": True,
            "endoscopy": True,
        })
    elif exam_key == "GASTROSKOPIA":
        is_sed = "w znieczuleniu" in v or "sedacja" in v
        profile.update({
            "duration_min": 120 if is_sed else 45,
            "sedation": is_sed,
            "fasting": True,
            "endoscopy": True,
        })
    elif exam_key == "BADANIA_KRWI":
        if "ogtt" in v or "krzywa" in v:
            profile.update({"duration_min": 180, "fasting": True, "blood_draw": True, "ogtt": True})
        elif "psa" in v:
            profile.update({"duration_min": 20, "blood_draw": True})
        else:
            profile.update({"duration_min": 20, "fasting": True, "blood_draw": True})
    elif exam_key == "MARKERY":
        profile.update({"duration_min": 20, "fasting": True, "blood_draw": True})
    elif exam_key == "GENETYCZNE":
        is_blood = "krwi" in v
        profile.update({"duration_min": 25, "blood_draw": is_blood})
    elif exam_key == "EEG":
        is_dep = "deprywacji" in v
        profile.update({
            "duration_min": 90 if is_dep else 60,
            "eat_before": True,
            "sleep_deprivation": is_dep,
        })
    elif exam_key == "EMG":
        profile.update({"duration_min": 45, "eat_before": True})
    elif exam_key == "POZ":
        profile.update({"duration_min": 30})

    return profile


def _entry_dt(entry: dict) -> datetime:
    return datetime.strptime(f"{entry['date']} {entry['time']}", "%Y-%m-%d %H:%M")


def _format_duration_pl(minutes: int) -> str:
    if minutes < 60:
        return f"{minutes} min"
    hrs, rem = divmod(minutes, 60)
    if rem == 0:
        return f"{hrs} godz."
    return f"{hrs} godz. {rem} min"


def _find_suggested_free_date(
    base_date: date,
    new_prof: dict,
    saved_exams: list[dict],
    min_offset_days: int = 2,
    exclude_id: str | None = None,
) -> date:
    """Wyszukuje najbliższy bezpieczny dzień wolny od badań oraz kolizji kontrastu/izotopu."""
    existing = [e for e in saved_exams if e.get("id") != exclude_id]
    existing_dates = {datetime.strptime(e["date"], "%Y-%m-%d").date() for e in existing}

    contrast_or_iso_dates: list[date] = []
    for e in existing:
        ep = get_exam_schedule_profile(e["exam_key"], e["variant"])
        if ep["contrast"] or ep["isotope"]:
            contrast_or_iso_dates.append(datetime.strptime(e["date"], "%Y-%m-%d").date())

    start_candidate = max(date.today(), base_date + timedelta(days=min_offset_days))
    for offset in range(0, 60):
        cand = start_candidate + timedelta(days=offset)
        if cand in existing_dates:
            continue
        if (new_prof["contrast"] or new_prof["isotope"]) and any(
            abs((cand - d).days) < 2 for d in contrast_or_iso_dates
        ):
            continue
        return cand
    return start_candidate


def _find_suggested_same_day_time(
    same_day_entries: list[dict],
    new_prof: dict,
    buffer_min: int = 45,
) -> str | None:
    """Proponuje bezpieczną godzinę tego samego dnia (po zakończeniu pozostałych badań + bufor), jeśli mieści się do 18:00."""
    if not same_day_entries:
        return None
    latest_end = None
    for e in same_day_entries:
        ep = get_exam_schedule_profile(e["exam_key"], e["variant"])
        end_dt = _entry_dt(e) + timedelta(minutes=ep["duration_min"] + buffer_min)
        if latest_end is None or end_dt > latest_end:
            latest_end = end_dt

    if latest_end is None:
        return None

    # Zaokrąglij w górę do pełnych 15 minut
    rem = latest_end.minute % 15
    if rem:
        latest_end += timedelta(minutes=(15 - rem))
    latest_end = latest_end.replace(second=0, microsecond=0)

    target_day = datetime.strptime(same_day_entries[0]["date"], "%Y-%m-%d").date()
    if latest_end.date() != target_day:
        return None
    if latest_end.hour > 18 or (latest_end.hour == 18 and latest_end.minute > 0):
        return None
    # Nie proponuj badania na czczo o późnej popołudniowej godzinie (np. po 14:00)
    if new_prof["fasting"] and latest_end.hour >= 14:
        return None
    return latest_end.strftime("%H:%M")


def analyze_exam_conflicts(
    new_entry: dict,
    saved_exams: list[dict],
    exclude_id: str | None = None,
) -> dict:
    """
    Analizuje wszystkie potencjalne kolizje terminu nowego badania z już zapisanymi badaniami:
    - podwójny kontrast (jod+jod, jod+gadolin, gadolin+gadolin) tego samego dnia lub w odstępie < 48 h,
    - kolizje czasowe (nakładanie się lub zbyt krótki odstęp < 45 min),
    - medycyna nuklearna (PET-CT / Scyntygrafia vs izotop, kontrast jodowy, bliskie badania),
    - sedacja / znieczulenie i EEG po deprywacji snu,
    - sprzeczne przygotowanie (na czczo vs posiłek, krzywa OGTT, oczyszczanie do kolonoskopii, biopsja przed obrazowaniem piersi, krew po kontraście),
    - ogólne ostrzeżenie przy wielu badaniach w jednym dniu.
    """
    new_dt = _entry_dt(new_entry)
    new_date = new_dt.date()
    new_prof = get_exam_schedule_profile(new_entry["exam_key"], new_entry["variant"])
    new_end = new_dt + timedelta(minutes=new_prof["duration_min"])

    others = [e for e in saved_exams if e.get("id") != exclude_id]
    same_day = sorted(
        [e for e in others if e["date"] == new_entry["date"]],
        key=lambda x: x["time"],
    )

    warnings: list[dict] = []
    recommend_date_change = False
    min_date_gap_days = 1

    def add_warning(severity: str, category: str, title: str, reason: str, suggestion: str = "") -> None:
        warnings.append({
            "severity": severity,  # "high" | "medium"
            "category": category,
            "title": title,
            "reason": reason,
            "suggestion": suggestion,
        })

    # --------------------------------------------------------
    # 1. SPRAWDZENIE BADAŃ Z TEGO SAMEGO DNIA
    # --------------------------------------------------------
    for other in same_day:
        o_dt = _entry_dt(other)
        o_prof = get_exam_schedule_profile(other["exam_key"], other["variant"])
        o_end = o_dt + timedelta(minutes=o_prof["duration_min"])
        o_label = f"{other['exam_short']} ({other['variant']}, godz. {other['time']})"

        # Czy to jedno wspólne pobranie krwi? (np. Badania z krwi bez OGTT + Markery / Genetyczne z krwi)
        both_simple_blood = (
            new_prof["blood_draw"]
            and o_prof["blood_draw"]
            and not new_prof["ogtt"]
            and not o_prof["ogtt"]
        )
        # Czy to potencjalnie łączona gastroskopia + kolonoskopia?
        both_gastro_kolo = {new_entry["exam_key"], other["exam_key"]} == {"GASTROSKOPIA", "KOLONOSKOPIA"}

        # A. DWA BADANIA Z KONTRASTEM TEGO SAMEGO DNIA
        if new_prof["contrast"] and o_prof["contrast"]:
            recommend_date_change = True
            min_date_gap_days = max(min_date_gap_days, 2)
            if new_prof["contrast"] == "iodine" and o_prof["contrast"] == "iodine":
                add_warning(
                    "high",
                    "contrast",
                    f"Dwa badania z kontrastem jodowym tego samego dnia ({new_entry['exam_short']} + {other['exam_short']})",
                    (
                        f"Masz już zapisane badanie z kontrastem jodowym: {o_label}. "
                        "Podanie podwójnej dawki jodowego środka kontrastowego w jednym dniu znacząco obciąża nerki "
                        "(zwiększa ryzyko pokontrastowego uszkodzenia nerek) i podnosi ryzyko działań niepożądanych. "
                        "W praktyce radiologicznej zaleca się zachować co najmniej 24–48 godzin odstępu między badaniami z kontrastem jodowym "
                        "(a przy obniżonym eGFR nawet więcej — ostatecznie decyduje lekarz)."
                    ),
                    "Sugerujemy zmianę terminu jednego z badań na inny dzień (min. 2 dni odstępu) i dobre nawodnienie.",
                )
            elif new_prof["contrast"] == "gadolinium" and o_prof["contrast"] == "gadolinium":
                add_warning(
                    "high",
                    "contrast",
                    f"Dwa badania z kontrastem gadolinowym tego samego dnia ({new_entry['exam_short']} + {other['exam_short']})",
                    (
                        f"Masz już zapisane badanie MR z kontrastem: {o_label}. "
                        "Podwójne podanie kontrastu gadolinowego jednego dnia dodatkowo obciąża nerki i utrudnia ocenę ewentualnej reakcji alergicznej. "
                        "Jeśli oba badania dotyczą różnych okolic, zapytaj pracownię, czy nie można wykonać ich w jednym skanie, albo rozłóż je na różne dni (min. 24–48 godz. odstępu)."
                    ),
                    "Sugerujemy przełożenie jednego z badań na inny dzień (min. 2 dni odstępu).",
                )
            else:
                add_warning(
                    "high",
                    "contrast",
                    f"Kontrast jodowy i gadolinowy tego samego dnia ({new_entry['exam_short']} + {other['exam_short']})",
                    (
                        f"Masz już zapisane inne badanie z kontrastem: {o_label}. "
                        "Zarówno kontrast jodowy (TK / Mammografia CESM / Biopsja CEM), jak i gadolinowy (MR) są wydalane przez nerki — "
                        "ich łączenie w jednym dniu zwiększa obciążenie nerek, a w razie reakcji nadwrażliwości utrudnia ustalenie, który preparat ją wywołał."
                    ),
                    "Sugerujemy zmianę terminu jednego z badań na inny dzień (min. 24–48 godz. odstępu).",
                )

        # B. DWA BADANIA MEDYCYNY NUKLEARNEJ (IZOTOPOWE) TEGO SAMEGO DNIA
        if new_prof["isotope"] and o_prof["isotope"]:
            recommend_date_change = True
            min_date_gap_days = max(min_date_gap_days, 2)
            add_warning(
                "high",
                "isotope",
                f"Dwa badania izotopowe tego samego dnia ({new_entry['exam_short']} + {other['exam_short']})",
                (
                    f"Masz już zapisane badanie medycyny nuklearnej: {o_label}. "
                    "Podane radioznaczniki wzajemnie zakłócają obrazowanie w skanerach (PET / gammakamera) i mogą uniemożliwić wiarygodną ocenę badania; "
                    "ponadto każde z nich trwa 2,5–4 godziny."
                ),
                "Koniecznie przełóż jedno z badań na inny dzień (min. 2 dni odstępu) i potwierdź kolejność w zakładzie medycyny nuklearnej.",
            )

        # C. PET-CT LUB SCYNTYGRAFIA + INNE BADANIE TEGO SAMEGO DNIA
        elif new_prof["isotope"] or o_prof["isotope"]:
            iso_entry, non_iso_entry = (new_entry, other) if new_prof["isotope"] else (other, new_entry)
            iso_prof, non_iso_prof = (new_prof, o_prof) if new_prof["isotope"] else (o_prof, new_prof)
            iso_dt, non_iso_dt = (new_dt, o_dt) if new_prof["isotope"] else (o_dt, new_dt)

            if iso_prof["pet_fdg"] and non_iso_prof["ogtt"]:
                recommend_date_change = True
                min_date_gap_days = max(min_date_gap_days, 2)
                add_warning(
                    "high",
                    "prep",
                    "Krzywa cukrowa (OGTT) wyklucza PET-CT 18F-FDG tego samego dnia",
                    (
                        "Wypicie 75 g glukozy podczas krzywej OGTT gwałtownie podnosi poziom cukru i insuliny we krwi, "
                        "co całkowicie zaburza wychwyt radioznacznika 18F-FDG i zazwyczaj dyskwalifikuje badanie PET-CT."
                    ),
                    "Rozdziel te badania na dwa różne dni.",
                )
            elif iso_prof["thyroid_scint"] and non_iso_prof["contrast"] == "iodine":
                recommend_date_change = True
                min_date_gap_days = max(min_date_gap_days, 2)
                add_warning(
                    "high",
                    "isotope",
                    "Kontrast jodowy a scyntygrafia (zwłaszcza tarczycy)",
                    (
                        f"Jod zawarty w środku kontrastowym ({non_iso_entry['exam_short']}) blokuje wychwyt radioznacznika przez tarczycę "
                        "nawet na 4–6 tygodni. Jeśli Twoja scyntygrafia dotyczy tarczycy, wykonanie jej po kontraście jodowym może być niemiarodajne."
                    ),
                    "Skonsultuj kolejność z zakładem medycyny nuklearnej i przenieś jedno z badań na inny dzień.",
                )
            elif non_iso_dt >= iso_dt:
                recommend_date_change = True
                min_date_gap_days = max(min_date_gap_days, 1)
                add_warning(
                    "medium",
                    "isotope",
                    f"Inne badanie po badaniu izotopowym ({iso_entry['exam_short']})",
                    (
                        f"Badanie {iso_entry['exam_short']} trwa kilka godzin, a po podaniu radioznacznika przez resztę dnia "
                        "pacjent jest źródłem niewielkiego promieniowania dla personelu kolejnych pracowni. "
                        f"Łączenie go tego samego dnia z badaniem {non_iso_entry['exam_short']} bywa odradzane przez pracownie."
                    ),
                    "Najlepiej przenieść drugie badanie na inny dzień (albo wykonać je przed podaniem radioznacznika po uzgodnieniu z pracownią).",
                )

        # D. ZNIECZULENIE (SEDACJA) LUB EEG PO DEPRYWACJI SNU
        if (new_prof["sedation"] or o_prof["sedation"]) and not both_gastro_kolo:
            recommend_date_change = True
            min_date_gap_days = max(min_date_gap_days, 1)
            sed_name = new_entry["exam_short"] if new_prof["sedation"] else other["exam_short"]
            add_warning(
                "high",
                "sedation",
                f"Badanie w znieczuleniu (sedacji) tego samego dnia ({sed_name})",
                (
                    f"Po sedacji do badania {sed_name} przez 24 godziny występują senność, osłabiona koncentracja "
                    "oraz zakaz prowadzenia samochodu. Nie zaleca się tego samego dnia przemieszczać na inne badania ani podpisywać kolejnych zgód medycznych."
                ),
                "Przenieś jedno z badań na inny dzień.",
            )
        elif (new_prof["sedation"] or o_prof["sedation"]) and both_gastro_kolo:
            add_warning(
                "medium",
                "sedation",
                "Gastroskopia i kolonoskopia tego samego dnia",
                (
                    "Jeśli oba badania są zaplanowane jako jeden łączony zabieg w tej samej pracowni i w jednym znieczuleniu — "
                    "możesz zapisać oba terminy. Jeśli jednak są w osobnych placówkach lub w dużym odstępie godzinowym, "
                    "po sedacji nie należy odbywać kolejnej wizyty tego samego dnia."
                ),
                "Upewnij się w rejestracji, czy badania odbywają się łącznie podczas jednej wizyty.",
            )

        if new_prof["sleep_deprivation"] or o_prof["sleep_deprivation"]:
            recommend_date_change = True
            min_date_gap_days = max(min_date_gap_days, 1)
            add_warning(
                "high",
                "prep",
                "EEG po deprywacji snu tego samego dnia co inne badanie",
                (
                    "Po nieprzespanej nocy przed EEG organizm jest skrajnie zmęczony (obowiązuje zakaz prowadzenia auta), "
                    "co utrudnia przygotowanie i bezpieczne przejście kolejnego badania tego samego dnia."
                ),
                "Zaplanuj drugie badanie na inny dzień, gdy będziesz wypoczęty.",
            )

        # E. KOLIZJA CZASOWA (NAKŁADANIE SIĘ LUB ZBYT KRÓTKI ODSTĘP < 45 MIN)
        if not both_simple_blood and not both_gastro_kolo:
            if new_dt <= o_dt:
                first_name, first_dt, first_end, first_dur = new_entry["exam_short"], new_dt, new_end, new_prof["duration_min"]
                second_name, second_dt = other["exam_short"], o_dt
            else:
                first_name, first_dt, first_end, first_dur = other["exam_short"], o_dt, o_end, o_prof["duration_min"]
                second_name, second_dt = new_entry["exam_short"], new_dt

            gap_min = int((second_dt - first_end).total_seconds() // 60)

            if new_entry["exam_key"] == other["exam_key"] and new_dt == o_dt:
                add_warning(
                    "high",
                    "time",
                    f"Masz już zapisane badanie {other['exam_short']} dokładnie o godz. {other['time']}",
                    (
                        f"W pamięci urządzenia widnieje już identyczny termin: {o_label}. "
                        "Sprawdź, czy nie dodajesz tego samego badania drugi raz."
                    ),
                    "Jeśli to osobne badanie, ustaw inną godzinę lub inny dzień.",
                )
            elif gap_min < 0:
                add_warning(
                    "high",
                    "time",
                    f"Badania nakładają się na siebie czasowo ({first_name} i {second_name})",
                    (
                        f"Badanie {first_name} (start {first_dt.strftime('%H:%M')}, szacowany czas pobytu ok. {_format_duration_pl(first_dur)}) "
                        f"skończy się prawdopodobnie ok. godz. {first_end.strftime('%H:%M')}. "
                        f"Drugie badanie ({second_name}) zaczyna się już o godz. {second_dt.strftime('%H:%M')}, więc terminy się pokrywają."
                    ),
                    "Przesuń godzinę jednego z badań (zostaw min. 45–60 min zapasu) albo wybierz inny dzień.",
                )
            elif gap_min < 45:
                add_warning(
                    "medium",
                    "time",
                    f"Bardzo krótki odstęp między badaniami ({gap_min} min zapasu)",
                    (
                        f"Po badaniu {first_name} (koniec ok. {first_end.strftime('%H:%M')}) do rozpoczęcia {second_name} "
                        f"({second_dt.strftime('%H:%M')}) zostaje tylko ok. {gap_min} minut. "
                        "Drobne opóźnienie w pracowni, czas na rejestrację, obserwację po badaniu lub dojazd mogą spowodować spóźnienie."
                    ),
                    "Zalecamy zachować minimum 45–60 minut przerwy między zakończeniem pierwszego a początkiem drugiego badania.",
                )

        # F. SPRZECZNE WYMAGANIA PRZYGOTOWANIA (NA CZCZO VS POSIŁEK / OGTT / KOLONOSKOPIA / BIOPSJA PIERSI / KREW PO KONTRAŚCIE)
        if (new_prof["fasting"] and o_prof["eat_before"]) or (o_prof["fasting"] and new_prof["eat_before"]):
            fast_e, fast_dt = (new_entry, new_dt) if new_prof["fasting"] else (other, o_dt)
            eat_e, eat_dt = (other, o_dt) if new_prof["fasting"] else (new_entry, new_dt)
            if eat_dt <= fast_dt:
                recommend_date_change = True
                add_warning(
                    "high",
                    "prep",
                    f"Sprzeczne przygotowanie: posiłek przed {eat_e['exam_short']} a bycie na czczo przed {fast_e['exam_short']}",
                    (
                        f"Przed badaniem {eat_e['exam_short']} ({eat_dt.strftime('%H:%M')}) zaleca się zjedzenie posiłku, "
                        f"natomiast późniejsze badanie {fast_e['exam_short']} ({fast_dt.strftime('%H:%M')}) wymaga pozostania na czczo (zwykle 4–8 godz.). "
                        "W tej kolejności nie da się prawidłowo przygotować do obu badań."
                    ),
                    "Rozdziel badania na dwa różne dni albo ustaw badanie na czczo jako pierwsze wcześnie rano.",
                )
            else:
                add_warning(
                    "medium",
                    "prep",
                    f"Pamiętaj o zjedzeniu posiłku między {fast_e['exam_short']} a {eat_e['exam_short']}",
                    (
                        f"Na badanie {fast_e['exam_short']} ({fast_dt.strftime('%H:%M')}) idziesz na czczo, "
                        f"natomiast przed {eat_e['exam_short']} ({eat_dt.strftime('%H:%M')}) należy zjeść lekki posiłek "
                        "(zmniejsza ryzyko osłabienia lub zafałszowania zapisu EEG)."
                    ),
                    "Upewnij się, że masz wystarczająco czasu na spokojny posiłek między badaniami.",
                )

        if (new_prof["ogtt"] or o_prof["ogtt"]) and not (new_prof["isotope"] or o_prof["isotope"]):
            recommend_date_change = True
            add_warning(
                "high",
                "prep",
                "Krzywa cukrowa (OGTT) wymaga 2–3 godzin spokojnego siedzenia na miejscu",
                (
                    "Podczas testu obciążenia glukozą 75 g nie wolno chodzić, przemieszczać się między gabinetami ani jeść przez 2–3 godziny. "
                    "Łączenie OGTT z innymi badaniami tego samego dnia często kończy się przerwaniem testu lub spóźnieniem."
                ),
                "Najlepiej przeznaczyć ten poranek wyłącznie na krzywą OGTT, a drugie badanie przełożyć na inny dzień.",
            )

        if (new_prof["bowel_prep"] or o_prof["bowel_prep"]) and not both_gastro_kolo:
            recommend_date_change = True
            add_warning(
                "medium",
                "prep",
                "Przygotowanie do kolonoskopii utrudnia inne badania tego samego dnia",
                (
                    "Dzień przed i rano w dniu kolonoskopii trwa intensywne oczyszczanie jelita (dieta płynna, preparat przeczyszczający), "
                    "co wiąże się z częstym korzystaniem z toalety i osłabieniem organizmu."
                ),
                "Dla własnego komfortu i bezpieczeństwa rozważ przeniesienie drugiego badania na inny dzień.",
            )

        if (new_prof["breast_biopsy"] and o_prof["breast_imaging"]) or (o_prof["breast_biopsy"] and new_prof["breast_imaging"]):
            bio_dt = new_dt if new_prof["breast_biopsy"] else o_dt
            img_dt = o_dt if new_prof["breast_biopsy"] else new_dt
            if bio_dt <= img_dt:
                recommend_date_change = True
                add_warning(
                    "high",
                    "prep",
                    "Biopsja piersi zaplanowana przed badaniem obrazowym piersi",
                    (
                        "Po biopsji w piersi może powstać obrzęk lub krwiak, które zniekształcają obraz w mammografii/USG "
                        "i sprawiają, że ucisk podczas mammografii jest bardzo bolesny. Obrazowanie wykonuje się zawsze PRZED biopsją."
                    ),
                    "Ustaw badanie obrazowe piersi przed biopsją albo przełóż je na inny dzień po konsultacji z lekarzem.",
                )

        if (new_prof["blood_draw"] and o_prof["contrast"]) or (o_prof["blood_draw"] and new_prof["contrast"]):
            blood_dt = new_dt if new_prof["blood_draw"] else o_dt
            contr_dt = o_dt if new_prof["blood_draw"] else new_dt
            if blood_dt > contr_dt:
                add_warning(
                    "medium",
                    "prep",
                    "Badanie z krwi zaplanowane PO podaniu środka kontrastowego",
                    (
                        "Środek kontrastowy podany dożylnie może przejściowo wpływać na część wyników laboratoryjnych, "
                        "a wynik kreatyniny/eGFR jest potrzebny jeszcze PRZED podaniem kontrastu."
                    ),
                    "Wykonaj pobranie krwi wcześniej (najlepiej 1–7 dni przed badaniem z kontrastem).",
                )

    # --------------------------------------------------------
    # 2. SPRAWDZENIE BADAŃ Z SĄSIEDNICH DNI (KONTRAST < 48 H, JOD PRZED SCYNTYGRAFIĄ TARCZYCY, BIOPSJA PRZED PET)
    # --------------------------------------------------------
    for other in others:
        if other["date"] == new_entry["date"]:
            continue
        o_dt = _entry_dt(other)
        day_diff = (new_date - o_dt.date()).days
        hours_diff = abs((new_dt - o_dt).total_seconds()) / 3600.0
        o_prof = get_exam_schedule_profile(other["exam_key"], other["variant"])
        o_date_pl = o_dt.strftime("%d.%m.%Y")

        # Dwa badania z kontrastem w odstępie < 48 godzin (dzień po dniu)
        if new_prof["contrast"] and o_prof["contrast"] and hours_diff < 48:
            recommend_date_change = True
            min_date_gap_days = max(min_date_gap_days, 2)
            sev = "high" if hours_diff < 24 else "medium"
            add_warning(
                sev,
                "contrast",
                f"Krótki odstęp ({int(round(hours_diff))} godz.) między badaniami z kontrastem",
                (
                    f"Na dzień {o_date_pl} (godz. {other['time']}) masz już zapisane inne badanie z kontrastem: {other['exam_short']}. "
                    "Aby dać nerkom czas na bezpieczne wydalenie środka kontrastowego, zaleca się zwykle odstęp co najmniej 24–48 godzin "
                    "między podaniami kontrastu (szczególnie przy obniżonym eGFR — decyzję podejmuje lekarz)."
                ),
                "Rozważ przesunięcie badania o 1–2 dni oraz intensywne nawadnianie między badaniami.",
            )

        # Kontrast jodowy w ciągu 28 dni PRZED scyntygrafią tarczycy
        if new_prof["thyroid_scint"] and o_prof["contrast"] == "iodine" and 0 < day_diff <= 28:
            recommend_date_change = True
            add_warning(
                "medium",
                "isotope",
                f"Badanie z kontrastem jodowym ({other['exam_short']}, {o_date_pl}) zaplanowane przed scyntygrafią",
                (
                    f"Między badaniem {other['exam_short']} z kontrastem jodowym a scyntygrafią mija {day_diff} dni. "
                    "Jeśli Twoja scyntygrafia dotyczy tarczycy, jod z kontrastu potrafi blokować wychwyt radioznacznika nawet przez 4–6 tygodni."
                ),
                "Koniecznie potwierdź kolejność i odstęp w zakładzie medycyny nuklearnej (scyntygrafię tarczycy wykonuje się przed kontrastem jodowym).",
            )
        elif new_prof["contrast"] == "iodine" and o_prof["thyroid_scint"] and -28 <= day_diff < 0:
            recommend_date_change = True
            add_warning(
                "medium",
                "isotope",
                f"Kontrast jodowy zaplanowany przed scyntygrafią ({other['exam_short']}, {o_date_pl})",
                (
                    f"Za {abs(day_diff)} dni masz zapisaną scyntygrafię ({other['variant']}). "
                    "Jeśli dotyczy tarczycy, podanie kontrastu jodowego wcześniej może zablokować wychwyt znacznika na 4–6 tygodni."
                ),
                "Potwierdź kolejność badań z lekarzem lub zakładem medycyny nuklearnej.",
            )

        # Biopsja w ciągu 1–7 dni PRZED PET-CT 18F-FDG
        if new_prof["pet_fdg"] and o_prof["invasive"] and 0 < day_diff <= 7:
            add_warning(
                "medium",
                "isotope",
                f"PET-CT 18F-FDG krótko ({day_diff} dni) po biopsji ({other['exam_short']}, {o_date_pl})",
                (
                    "Świeży stan zapalny i gojenie tkanek w miejscu wkłucia po biopsji mogą powodować wzmożony wychwyt glukozy 18F-FDG w PET-CT "
                    "i utrudniać ocenę wyniku."
                ),
                "Poinformuj pracownię PET o dacie biopsji lub skonsultuj z onkologiem optymalny odstęp.",
            )

    # --------------------------------------------------------
    # 3. OGÓLNE OSTRZEŻENIE: KILKA BADAŃ JEDNEGO DNIA
    # --------------------------------------------------------
    if same_day:
        total_day_count = len(same_day) + 1
        all_simple_blood = all(
            (
                new_prof["blood_draw"]
                and not new_prof["ogtt"]
                and get_exam_schedule_profile(e["exam_key"], e["variant"])["blood_draw"]
                and not get_exam_schedule_profile(e["exam_key"], e["variant"])["ogtt"]
            )
            for e in same_day
        )
        if not warnings:
            if all_simple_blood:
                add_warning(
                    "medium",
                    "multi_day",
                    f"Kilka badań z krwi tego samego dnia ({total_day_count} badania)",
                    (
                        "Masz już zapisane inne badanie z krwi w tym dniu. Jeśli oba wykonujesz podczas jednego pobrania w tym samym laboratorium, "
                        "ich połączenie jest jak najbardziej możliwe — pamiętaj tylko o zastosowaniu się do najsurowszych zaleceń "
                        "(np. na czczo, bez biotyny, bez roweru przy PSA)."
                    ),
                    "Potwierdź, czy na pewno chcesz zapisać oba badania tego samego dnia.",
                )
            else:
                add_warning(
                    "medium",
                    "multi_day",
                    f"Kilka badań jednego dnia ({total_day_count} badania w dniu {new_date.strftime('%d.%m.%Y')})",
                    (
                        "Masz już zaplanowane badanie w tym dniu. Nawet przy większym odstępie godzinowym "
                        "opóźnienia w pracowniach, dojazdy i różne wymagania przygotowania (np. nawodnienie, bycie na czczo) "
                        "potrafią być męczące."
                    ),
                    "Sprawdź godziny poniżej i potwierdź, czy na pewno chcesz zapisać kolejne badanie na ten sam dzień.",
                )

    has_warnings = len(warnings) > 0
    has_high = any(w["severity"] == "high" for w in warnings)
    has_contrast_issue = any(w["category"] == "contrast" for w in warnings)
    has_time_only = (
        has_warnings
        and not recommend_date_change
        and all(w["category"] in ("time", "multi_day") for w in warnings)
    )

    suggested_date = None
    suggested_time = None
    if has_warnings:
        suggested_date = _find_suggested_free_date(
            new_date,
            new_prof,
            saved_exams,
            min_offset_days=min_date_gap_days if recommend_date_change else 1,
            exclude_id=exclude_id,
        ).strftime("%Y-%m-%d")
        if has_time_only and same_day:
            suggested_time = _find_suggested_same_day_time(same_day, new_prof, buffer_min=45)

    # Podsumowanie badań w tym dniu (posortowane chronologicznie)
    day_summary = []
    for e in same_day:
        ep = get_exam_schedule_profile(e["exam_key"], e["variant"])
        e_start = _entry_dt(e)
        e_end = e_start + timedelta(minutes=ep["duration_min"])
        day_summary.append({
            "exam_short": e["exam_short"],
            "variant": e["variant"],
            "time": e["time"],
            "end_time": e_end.strftime("%H:%M"),
            "duration_label": _format_duration_pl(ep["duration_min"]),
            "has_contrast": bool(ep["contrast"]),
        })

    return {
        "has_warnings": has_warnings,
        "has_high": has_high,
        "has_contrast_issue": has_contrast_issue,
        "recommend_date_change": recommend_date_change,
        "same_day_count": len(same_day),
        "day_summary": day_summary,
        "warnings": warnings,
        "suggested_date": suggested_date,
        "suggested_time": suggested_time,
        "new_duration_label": _format_duration_pl(new_prof["duration_min"]),
    }
