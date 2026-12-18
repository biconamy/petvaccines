# === Stage 21: Просмотр истории ===
# Project: PetVaccines
def format_pet_history(pet: dict) -> str:
    name = pet.get("clichka", "Безымянный")
    species = pet.get("vid", "Неизвестный")
    birth = pet.get("data_rozhdeniya")
    weight = pet.get("ves")

    lines = []
    lines.append(f"Питомец: {name}")
    lines.append(f"Вид: {species}")

    if birth:
        lines.append(f"Дата рождения: {birth}")
    else:
        lines.append("Дата рождения: неизвестно")

    if weight is not None:
        lines.append(f"Вес: {weight} кг")
    else:
        lines.append("Вес: неизвестно")

    return "\n".join(lines)


def format_pet_history_compact(pet: dict) -> str:
    name = pet.get("clichka", "Безымянный")
    species = pet.get("vid", "Неизвестный")
    birth = pet.get("data_rozhdeniya")
    weight = pet.get("ves")

    parts = [
        f"{name} ({species})",
        f"Р. {birth or 'н/д'}",
        f"Вес {weight if weight is not None else 'н/д'} кг",
    ]
    return " | ".join(parts)


def print_pet_history(pet: dict) -> None:
    print(format_pet_history(pet))
    print()
    print(format_pet_history_compact(pet))


if __name__ == "__main__":
    sample_pet = {
        "clichka": "Барон",
        "vid": "Собака",
        "data_rozhdeniya": "2024-03-15",
        "ves": 12.5,
    }
    print_pet_history(sample_pet)
