# === Stage 22: Общая сводка ===
# Project: PetVaccines
def summarize_pets(pets):
    counts = {}
    for pet in pets:
        counts[pet["вид"]] = counts.get(pet["вид"], 0) + 1
    most_recent = []
    for pet in pets:
        birth = pet.get("дата рождения")
        if birth:
            most_recent.append((birth, pet["кличка"], pet["вид"]))
    most_recent.sort(reverse=True)
    return counts, most_recent[:5]
