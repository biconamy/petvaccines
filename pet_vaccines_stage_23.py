# === Stage 23: Недельный отчёт ===
# Project: PetVaccines
def format_pet_row(pet):
    name = pet.get("name", "безымянный")
    kind = pet.get("kind", "неизвестно")
    birth = pet.get("birth_date", "н/д")
    weight = pet.get("weight", "н/д")
    return f"{name:<20} {kind:<12} {birth:<12} {weight}"


def format_vaccine_row(vaccine):
    name = vaccine.get("name", "неизвестная")
    pathogen = vaccine.get("pathogen", "неизвестный")
    route = vaccine.get("route", "неизвестно")
    return f"{name:<20} {pathogen:<20} {route}"


def get_pet_vaccines(pets, vaccines):
    pet_vaccines = []
    for pet in pets:
        pet_id = pet.get("id")
        pet_vaccine_ids = pet.get("vaccine_ids", [])
        for vaccine_id in pet_vaccine_ids:
            for vaccine in vaccines:
                if vaccine.get("id") == vaccine_id:
                    pet_vaccines.append((pet, vaccine))
    return pet_vaccines


def generate_weekly_report(pets, vaccines, start_date, end_date):
    header = f"{'Питомец':<20} {'Вид':<12} {'Родился':<12} {'Вес':<8} | {'Прививка':<20} {'Патоген':<20} {'Метод':<12}"
    separator = "-" * len(header)
    report_lines = [header, separator]

    for pet, vaccine in get_pet_vaccines(pets, vaccines):
        pet_row = format_pet_row(pet)
        vaccine_row = format_vaccine_row(vaccine)
        report_lines.append(f"{pet_row} | {vaccine_row}")

    return "\n".join(report_lines)


if __name__ == "__main__":
    pets = [
        {"id": 1, "name": "Рекс", "kind": "собака", "birth_date": "2023-01-15", "weight": "12.5 кг"},
        {"id": 2, "name": "Барсик", "kind": "кошка", "birth_date": "2022-06-20", "weight": "4.2 кг"},
    ]
    vaccines = [
        {"id": 101, "name": "Нобивак", "pathogen": "бешенство", "route": "внутримышечно"},
        {"id": 102, "name": "Мультикан", "pathogen": "чума", "route": "подкожно"},
    ]
    pets[0]["vaccine_ids"] = [101, 102]
    pets[1]["vaccine_ids"] = [101]

    report = generate_weekly_report(pets, vaccines, "2024-01-01", "2024-01-07")
    print(report)
