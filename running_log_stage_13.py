# === Stage 13: Постраничный вывод ===
# Project: RunningLog
from typing import List, Tuple


def page_range(total: int, page_size: int, page: int = 1) -> Tuple[int, int]:
    """Возвращает кортеж (начальный индекс, количество записей) для страницы.

    total      - общее число элементов
    page_size  - размер одной страницы
    page       - номер страницы (1-based)
    """
    if page_size <= 0:
        raise ValueError("page_size должен быть больше нуля")
    if page <= 0:
        raise ValueError("page должен быть больше нуля")

    pages = (total + page_size - 1) // page_size
    if page > pages:
        return 0, 0

    start = (page - 1) * page_size
    return start, min(page_size, total - start)


def page_list(items: List, page_size: int, page: int = 1) -> List:
    """Возвращает подмножество items для указанной страницы."""
    start, size = page_range(len(items), page_size, page)
    return items[start:start + size]


def page_info(total: int, page_size: int, page: int = 1) -> dict:
    """Собирает метаданные о пагинации для отображения в интерфейсе."""
    start, size = page_range(total, page_size, page)
    pages = (total + page_size - 1) // page_size if page_size else 0
    return {
        "page": page,
        "page_size": page_size,
        "total": total,
        "pages": pages,
        "start": start,
        "size": size,
    }
