# === Stage 16: Массовое обновление ===
# Project: PetVaccines
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date
from typing import Callable, Iterable, Optional

__all__ = ["Pet", "Vaccine", "update_pets_by_condition", "preview_update"]


@dataclass
class Pet:
    name: str
    kind: str
    birth_date: date
    weight: float
    vaccines: list[Vaccine] = field(default_factory=list)


@dataclass
class Vaccine:
    name: str
    administered_date: Optional[date] = None
    next_due_date: Optional[date] = None


def _iterable_of(value):
    if isinstance(value, (list, tuple, set)):
        return list(value)
    return [value]


def _filter_by_condition(pets, condition):
    return [pet for pet in pets if condition(pet)]


def _preview_update(pets, condition, changes):
    updated = []
    for pet in pets:
        if condition(pet):
            preview = dict(pet)
            for key, value in changes.items():
                preview[key] = value(pet)
            updated.append(preview)
    return updated


def update_pets_by_condition(
    pets,
    condition,
    changes,
    strict=False,
):
    """Массовое обновление выбранных «питомец» по условию.

    «changes» — маппинг «ключ_поля» к callable(pet) -> новое значение.
    «strict» — если True, бросает ValueError, если ни один «питомец» не выбран.
    Возвращает список обновлённых «питомец» (в исходном порядке).
    """
    pets = _iterable_of(pets)
    selected = _filter_by_condition(pets, condition)
    preview = _preview_update(pets, condition, changes)

    if strict and len(selected) == 0:
        raise ValueError("Никто не выбран по условию")

    for pet in selected:
        for key, value in changes.items():
            setattr(pet, key, value(pet))

    return preview
