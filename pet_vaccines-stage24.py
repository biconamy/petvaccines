# === Stage 24: Месячный отчёт ===
# Project: PetVaccines
import datetime


def parse_date(value):
    """Преобразует строку даты в объект datetime.date."""
    return datetime.datetime.strptime(value, "%Y-%m-%d").date()


def format_month(month):
    """Форматирует объект datetime.date в читаемое название месяца."""
    return month.strftime("%B %Y")


def summarize_vaccines(vaccines, reference_date=None):
    """Считывает суммарные показатели за период и группирует данные.

    Принимает коллекцию объектов прививок и возвращает словарь с
    количествами по видам животных, статусами прививок и общим числом.
    """
    reference_date = reference_date or datetime.date.today()
    current_month = reference_date.month
    current_year = reference_date.year

    summary = {
        "total": 0,
        "by_species": {},
        "by_status": {},
        "by_month": {},
    }

    for vaccine in vaccines:
        species = vaccine.species
        status = vaccine.status
        month_key = vaccine.administration_date.strftime("%Y-%m")

        summary["total"] += 1

        by_species = summary["by_species"]
        by_species[species] = by_species.get(species, 0) + 1

        by_status = summary["by_status"]
        by_status[status] = by_status.get(status, 0) + 1

        by_month = summary["by_month"]
        by_month[month_key] = by_month.get(month_key, 0) + 1

    return summary


def get_month_vaccines(vaccines, month, year):
    """Отбирает прививки, относящиеся к указанному месяцу."""
    target_month = datetime.date(year, month, 1)

    selected = []
    for vaccine in vaccines:
        administration_date = vaccine.administration_date
        if administration_date.year == year and administration_date.month == month:
            selected.append(vaccine)

    return selected


def compare_with_previous_month(current_month, previous_month, current_year, previous_year):
    """Сравнивает показатели двух месяцев и возвращает разницу."""
    differences = {
        "total": 0,
        "by_species": {},
        "by_status": {},
    }

    species_differences = {}

    for species in current_month["by_species"]:
        current_count = current_month["by_species"][species]
        previous_count = previous_month["by_species"].get(species, 0)
        difference = current_count - previous_count
        species_differences[species] = difference
        differences["by_species"][species] = difference

    for status in current_month["by_status"]:
        current_count = current_month["by_status"][status]
        previous_count = previous_month["by_status"].get(status, 0)
        difference = current_count - previous_count
        differences["by_status"][status] = difference

    differences["total"] = current_month["total"] - previous_month["total"]
    differences["species_differences"] = species_differences

    return differences


def build_monthly_report(vaccines, reference_date=None):
    """Формирует месячный отчёт с суммой показателей и сравнением."""
    reference_date = reference_date or datetime.date.today()
    current_month = reference_date.month
    current_year = reference_date.year

    current_vaccines = get_month_vaccines(vaccines, current_month, current_year)
    current_summary = summarize_vaccines(current_vaccines, reference_date)

    previous_month = current_month - 1
    if previous_month == 0:
        previous_month = 12
        previous_year = current_year - 1

    previous_vaccines = get_month_vaccines(vaccines, previous_month, previous_year)
    previous_summary = summarize_vaccines(previous_vaccines, reference_date)

    comparison = compare_with_previous_month(
        current_summary,
        previous_summary,
        current_year,
        previous_year,
    )

    report = {
        "current_month": format_month(reference_date),
        "previous_month": format_month(
            datetime.date(previous_year, previous_month, 1)
        ),
        "current_summary": current_summary,
        "previous_summary": previous_summary,
        "comparison": comparison,
    }

    return report


if __name__ == "__main__":
    from pets_vaccines import Pet, Vaccine

    sample_pet = Pet("Рекс", "собака", "2023-01-15", 12.5)

    january_vaccines = [
        Vaccine(sample_pet, "Бдошеп", "активная", datetime.date(2024, 1, 10)),
        Vaccine(sample_pet, "Дистон", "активная", datetime.date(2024, 1, 12)),
    ]

    december_vaccines = [
        Vaccine(sample_pet, "Бдошеп", "просроченная", datetime.date(2023, 12, 5)),
    ]

    report = build_monthly_report(january_vaccines + december_vaccines, datetime.date(2024, 1, 20))

    print(report["current_month"])
    print(report["previous_month"])
    print("Общее количество:", report["current_summary"]["total"])
    print("По видам:", report["current_summary"]["by_species"])
    print("По статусам:", report["current_summary"]["by_status"])
    print("Разница по общему числу:", report["comparison"]["total"])
    print("Разница по видам:", report["comparison"]["species_differences"])
