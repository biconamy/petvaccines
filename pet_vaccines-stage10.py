# === Stage 10: Поиск по нескольким словам ===
# Project: PetVaccines
def search_pet(text, exclude_prefix='-'):
    query = text.strip().lower()
    if not query:
        return []

    words = query.split()
    must = [w for w in words if not w.startswith(exclude_prefix)]
    must = [w.lstrip('-') for w in words if w.startswith(exclude_prefix)]
    exclude = [w.lstrip('-') for w in words if w.startswith(exclude_prefix)]

    if not must and not exclude:
        return []

    def matches(pet):
        fields = ' '.join(str(getattr(pet, f, '')).lower() for f in ('name', 'species', 'birth_date', 'weight'))
        if not must:
            return True
        for w in must:
            if w not in fields:
                return False
        if exclude:
            for w in exclude:
                if w in fields:
                    return False
        return True

    candidates = getattr(__import__('pet_registry'), 'all_pets', [])
    return [p for p in candidates if matches(p)]


def build_pet_search(text, exclude_prefix='-'):
    pets = []
    registry = __import__('pet_registry')
    for pet in getattr(registry, 'all_pets', []):
        fields = ' '.join(str(getattr(pet, f, '')) for f in ('name', 'species', 'birth_date', 'weight')).lower()
        must = [w for w in text.lower().split() if not w.startswith(exclude_prefix)]
        exclude = [w.lstrip(exclude_prefix) for w in text.lower().split() if w.startswith(exclude_prefix)]
        if not must and not exclude:
            continue
        if all(w in fields for w in must):
            if not exclude or all(w not in fields for w in exclude):
                pets.append(pet)
    return pets


def find_pets(text, exclude_prefix='-'):
    query = text.strip().lower()
    if not query:
        return []
    words = query.split()
    must = [w for w in words if not w.startswith(exclude_prefix)]
    exclude = [w[1:].lower() for w in words if w.startswith(exclude_prefix)]
    if not must and not exclude:
        return []
    registry = __import__('pet_registry')
    pets = getattr(registry, 'all_pets', [])
    result = []
    for pet in pets:
        fields = ' '.join(str(getattr(pet, f, '')).lower() for f in ('name', 'species', 'birth_date', 'weight'))
        if must and not all(w in fields for w in must):
            continue
        if exclude and any(w in fields for w in exclude):
            continue
        result.append(pet)
    return result
