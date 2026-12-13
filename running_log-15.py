# === Stage 15: Поиск дубликатов ===
# Project: RunningLog
from datetime import date


def normalize_date(value):
    if value is None:
        return None
    if isinstance(value, date):
        return value.isoformat()
    text = str(value).strip()
    replacements = {
        ".": "-",
        "/": "-",
        " ": "-",
        "Т": "-",
        "т": "-",
    }
    for original, replacement in replacements.items():
        text = text.replace(original, replacement)
    parts = text.split("-")
    if len(parts) == 3:
        year, month, day = parts
        return date(int(year), int(month), int(day))
    return None


def normalize_distance(value):
    if value is None:
        return None
    number = float(str(value).strip().replace(",", "."))
    if number < 0:
        return None
    return round(number, 3)


def normalize_time(value):
    if value is None:
        return None
    text = str(value).strip().replace(",", ".")
    if ":" in text:
        minutes, seconds = text.split(":")
        total_seconds = int(minutes) * 60 + int(seconds)
        return total_seconds
    if "-" in text:
        hours, minutes, seconds = text.split("-")
        total_seconds = int(hours) * 3600 + int(minutes) * 60 + int(seconds)
        return total_seconds
    return int(float(text))


def normalize_shoes(value):
    if value is None:
        return None
    return str(value).strip().lower()


def normalize_running(value):
    return {
        "date": normalize_date(value.get("date")),
        "distance": normalize_distance(value.get("distance")),
        "time": normalize_time(value.get("time")),
        "shoes": normalize_shoes(value.get("shoes")),
    }


def find_duplicates(runnings):
    normalized = [normalize_running(running) for running in runnings]
    signatures = {}
    for index, signature in enumerate(normalized):
        if signature is None:
            continue
        if signature["date"] is not None and signature["distance"] is not None:
            key = (signature["date"], signature["distance"])
        elif signature["distance"] is not None and signature["time"] is not None:
            key = ("distance_time", signature["distance"], signature["time"])
        elif signature["time"] is not None and signature["shoes"] is not None:
            key = ("time_shoes", signature["time"], signature["shoes"])
        else:
            continue
        if key not in signatures:
            signatures[key] = index
        else:
            return [
                (signatures[key], index)
                for signatures_key, signatures_value in signatures.items()
                if signatures_value == index
            ]
    return []
