# === Stage 17: Массовое обновление ===
# Project: RunningLog
from datetime import datetime


def preview_updates(records, conditions, updates):
    """Формирует список изменений для предварительного просмотра.

    records: список словарей с пробежками (каждый имеет ключи из полей сущности).
    conditions: список выражений-функций (bool(record) -> bool), определяющих выбор.
    updates: список выражений-функций (record -> dict), задающих новые значения полей.
    Возвращает список кортежей (индекс, {изменения}).
    """
    changes = []
    for index, record in enumerate(records):
        if not any(condition(record) for condition in conditions):
            continue
        updated = dict(record)
        for update in updates:
            for key, value in update(record).items():
                updated[key] = value
        record_changes = {
            key: (old, new)
            for key, old in updated.items()
            if key in record and old != new
        }
        if record_changes:
            changes.append((index, record_changes))
    return changes


def apply_updates(records, conditions, updates):
    """Применяет массовое обновление к выбранным пробежкам."""
    for index, record in enumerate(records):
        if not any(condition(record) for condition in conditions):
            continue
        for update in updates:
            for key, value in update(record).items():
                record[key] = value


def build_update_for_date(records, target_date, new_value):
    """Собирает условия и обновления для всех пробежек заданной даты."""
    def matches(record):
        return isinstance(record.get("date"), datetime) and record["date"].date() == target_date.date()

    def transform(record):
        return {"date": new_value}

    return matches, transform
