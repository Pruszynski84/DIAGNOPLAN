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
    return valid


def days_until(date_str: str) -> int:
    target = datetime.strptime(date_str, "%Y-%m-%d").date()
    return (target - date.today()).days


def get_upcoming_exams(saved_exams: list[dict]) -> list[dict]:
    upcoming = [e for e in saved_exams if days_until(e["date"]) >= 0]
    return sorted(upcoming, key=lambda x: f"{x['date']} {x['time']}")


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
