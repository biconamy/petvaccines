# === Stage 14: Быстрые фильтры ===
# Project: PetVaccines
from datetime import date, timedelta


def _parse_pet(pet):
    birth = pet.get("date_of_birth")
    if isinstance(birth, date):
        return birth
    if isinstance(birth, str):
        try:
            return date.fromisoformat(birth)
        except ValueError:
            return None
    return None


def _today():
    return date.today()


def filter_today(pets, now=None):
    today = now or _today()
    result = []
    for pet in pets:
        birth = _parse_pet(pet)
        if birth is not None and birth.year == today.year and birth.month == today.month and birth.day == today.day:
            result.append(pet)
    return result


def filter_this_week(pets, now=None):
    today = now or _today()
    start = today - timedelta(days=today.weekday())
    end = start + timedelta(days=6)
    result = []
    for pet in pets:
        birth = _parse_pet(pet)
        if birth is not None and start <= birth <= end:
            result.append(pet)
    return result


def filter_overdue(pets, now=None):
    today = now or _today()
    result = []
    for pet in pets:
        birth = _parse_pet(pet)
        if birth is not None and birth < today:
            result.append(pet)
    return result


def apply_fast_filters(pets, now=None):
    return {
        "today": filter_today(pets, now),
        "this_week": filter_this_week(pets, now),
        "overdue": filter_overdue(pets, now),
    }
