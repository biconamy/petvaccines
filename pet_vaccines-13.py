# === Stage 13: Постраничный вывод ===
# Project: PetVaccines
def paginate_pets(pets, page=1, per_page=10):
    """Разбивает список питомцев на страницы.

    pets: список объектов «питомец»
    page: номер страницы (нумерация с 1)
    per_page: размер страницы
    Возвращает кортеж (items, total_pages)
    """
    if per_page <= 0:
        per_page = 1
    if page < 1:
        page = 1

    total = len(pets)
    total_pages = (total + per_page - 1) // per_page if per_page else 0

    start = (page - 1) * per_page
    end = start + per_page

    items = pets[start:end]

    return items, total_pages


def build_pet_list_pages(pets, page=1, per_page=10):
    """Фабрика для построения пагинации с фиксированными параметрами."""
    return paginate_pets(pets, page=page, per_page=per_page)


class Page:
    """Контейнер результата пагинации."""

    def __init__(self, items, total_pages, page, per_page):
        self.items = items
        self.total_pages = total_pages
        self.page = page
        self.per_page = per_page

    def has_next(self):
        return self.page < self.total_pages

    def has_prev(self):
        return self.page > 1

    def __len__(self):
        return len(self.items)


def paginate_pets_object(pets, page=1, per_page=10):
    """Пагинация, возвращающая объект Page вместо кортежа."""
    items, total_pages = paginate_pets(pets, page=page, per_page=per_page)
    return Page(items, total_pages, page, per_page)
