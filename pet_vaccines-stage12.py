# === Stage 12: Группировка ===
# Project: PetVaccines
def group_by_species(pets):
    """Группирует список питомцев по полю «вид» и считает кол-во в каждой группе."""
    groups = {}
    for pet in pets:
        species = pet.get("вид")
        groups.setdefault(species, []).append(pet)
    return groups


def count_by_species(pets):
    """Считает количество питомцев в каждой группе «вид»."""
    counts = {}
    for pet in pets:
        species = pet.get("вид")
        counts[species] = counts.get(species, 0) + 1
    return counts


if __name__ == "__main__":
    sample_pets = [
        {"кличка": "Рекс", "вид": "собака", "дата_рождения": "2020-01-01", "вес": 25.5},
        {"кличка": "Барон", "вид": "собака", "дата_рождения": "2019-05-12", "вес": 30.2},
        {"кличка": "Котик", "вид": "кошка", "дата_рождения": "2021-03-08", "вес": 4.3},
        {"кличка": "Мурка", "вид": "кошка", "дата_рождения": "2022-07-19", "вес": 3.8},
        {"кличка": "Хамелеон", "вид": "рептилия", "дата_рождения": "2023-02-14", "вес": 1.2},
    ]

    grouped = group_by_species(sample_pets)
    for species, pets_in_group in grouped.items():
        print(f"Вид «{species}»: {len(pets_in_group)} питомцев")

    print("\nКоличество по видам:", count_by_species(sample_pets))
