# === Stage 14: Быстрые фильтры ===
# Project: RunningLog
import datetime


TODAY = datetime.date.today()


def _parse_date(value):
    if isinstance(value, datetime.datetime):
        return value.date()
    if isinstance(value, datetime.date):
        return value
    if isinstance(value, str):
        try:
            return datetime.date.fromisoformat(value.strip())
        except ValueError:
            return None
    return None


def _days_between(record_date, reference_date):
    return (reference_date - record_date).days


def filter_today(records):
    result = []
    for record in records:
        record_date = _parse_date(record.get("date"))
        if record_date is None:
            continue
        if record_date == TODAY:
            result.append(record)
    return result


def filter_this_week(records):
    start = TODAY - datetime.timedelta(days=TODAY.weekday())
    end = start + datetime.timedelta(days=6)
    result = []
    for record in records:
        record_date = _parse_date(record.get("date"))
        if record_date is None:
            continue
        if start <= record_date <= end:
            result.append(record)
    return result


def filter_overdue(records):
    result = []
    for record in records:
        record_date = _parse_date(record.get("date"))
        if record_date is None:
            continue
        if record_date < TODAY:
            result.append(record)
    return result
