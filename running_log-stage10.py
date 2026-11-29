# === Stage 10: Поиск по нескольким словам ===
# Project: RunningLog
import re


def parse_query(query):
    """Разбирает строку поиска в набор обязательных слов и исключений.

    Обязательные слова: любые токены, не начинающиеся с «-».
    Исключения: токены с префиксом «-» (например, «-Nike»).
    """
    words = []
    exclusions = []
    for token in query.split():
        if token.startswith("-"):
            exclusions.append(token[1:].strip())
        else:
            words.append(token.strip())
    return words, exclusions


def words_match(run, words, exclusions):
    """Проверяет, соответствует ли пробежка строке поиска.

    Соответствие:
      - все обязательные слова содержатся в обуви пробежки;
      - ни одно слово-исключение не встречается в обуви.
    """
    shoes = run.get("shoes", "").lower()
    for word in words:
        if word.lower() not in shoes:
            return False
    for exclusion in exclusions:
        if exclusion.lower() in shoes:
            return False
    return True


def find_runs(runs, query, limit=None):
    """Находит пробежки по строке поиска.

    Args:
        runs: список объектов пробежки.
        query: строка запроса с поддерживаемым префиксом «-» для исключений.
        limit: максимальное число результатов (по умолчанию без ограничения).

    Returns:
        список пробежек в порядке их следования в исходном списке.
    """
    words, exclusions = parse_query(query)
    results = []
    for run in runs:
        if words_match(run, words, exclusions):
            results.append(run)
    if limit is not None:
        results = results[:limit]
    return results
