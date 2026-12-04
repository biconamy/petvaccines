# === Stage 15: Поиск дубликатов ===
# Project: PetVaccines
from datetime import date


def normalize_name(name):
    if name is None:
        return ""
    return " ".join(name.strip().lower().split())


def normalize_species(species):
    if species is None:
        return ""
    return " ".join(species.strip().lower().split())


def normalize_birthdate(birthdate):
    if isinstance(birthdate, date):
        return birthdate.isoformat()
    if isinstance(birthdate, str):
        return " ".join(birthdate.strip().lower().split())
    return ""


def normalize_weight(weight):
    if weight is None:
        return 0.0
    try:
        return float(weight)
    except (TypeError, ValueError):
        return 0.0


def normalize_pet(pet):
    return (
        normalize_name(getattr(pet, "name", None)),
        normalize_species(getattr(pet, "species", None)),
        normalize_birthdate(getattr(pet, "birthdate", None)),
        normalize_weight(getattr(pet, "weight", None)),
    )


def pets_with_duplicates(pets):
    normalized = [normalize_pet(pet) for pet in pets]
    counts = {}
    for signature in normalized:
        counts[signature] = counts.get(signature, 0) + 1
    duplicates = [
        pet
        for pet, signature in zip(pets, normalized)
        if counts[signature] > 1
    ]
    return duplicates


def find_duplicate_groups(pets):
    normalized = [normalize_pet(pet) for pet in pets]
    groups = {}
    for pet, signature in zip(pets, normalized):
        groups.setdefault(signature, []).append(pet)
    return [group for group in groups.values() if len(group) > 1]
