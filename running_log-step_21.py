# === Stage 21: Просмотр истории ===
# Project: RunningLog
# runninglog/history.py

"""Модуль просмотра истории одной записи «пробежка» в компактном виде.

Работает с объектами с полями: дата, дистанция, время, обувь.
Использует только стандартную библиотеку.
"""

from datetime import date


def _parse_datetime(value):
    """Получить объект date из строки формата 'YYYY-MM-DD' или вернуть как есть."""
    if isinstance(value, date):
        return value
    if isinstance(value, str):
        return date.fromisoformat(value)
    return value


def _format_distance(distance_km):
    """Форматировать дистанцию в километрах с разделителем тысяч и одним знаком после запятой."""
    try:
        value = float(distance_km)
    except (TypeError, ValueError):
        return str(distance_km)
    return f"{value:,.1f} км"


def _format_time(seconds):
    """Форматировать время в секундах как часы:минуты:секунды."""
    try:
        total = int(seconds)
    except (TypeError, ValueError):
        return str(seconds)
    if total < 0:
        return "0:00:00"
    hours, remainder = divmod(total, 3600)
    minutes, secs = divmod(remainder, 60)
    return f"{hours:02d}:{minutes:02d}:{secs:02d}"


def format_run(run):
    """Сформировать компактное представление одной записи «пробежка».

    Возвращает строку вида:
        2024-05-17 | 12.5 км | 45:30 | Nike Pegasus 40
    """
    run_date = _parse_datetime(run.get("date"))
    distance = _format_distance(run.get("distance"))
    duration = _format_time(run.get("time"))
    shoe = run.get("shoe", "—")
    return f"{run_date} | {distance} | {duration} | {shoe}"


def format_run_with_segment(run, segment):
    """Формировать представление записи с дополнительной информацией об отрезке.

    Отрезок описывает участок пробежки: расстояние (км) и средний темп
    (минуты на километр). Если отрезок не передан, возвращается базовое
    представление.

    Возвращает строку вида:
        2024-05-17 | 12.5 км | 45:30 | Nike Pegasus 40
        отрезок: 1–6 км, темп 3:48/км
    """
    base = format_run(run)
    if not segment:
        return base

    segment_distance = _format_distance(segment.get("distance"))
    pace = segment.get("pace")
    pace_text = "—" if pace is None else f"{pace:g} мин/км"
    segment_line = f"отрезок: {segment_distance}, темп {pace_text}"
