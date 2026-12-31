# === Stage 26: Серии по дням ===
# Project: PetVaccines
from datetime import date, timedelta


def _to_date(value):
    if isinstance(value, date):
        return value
    if isinstance(value, str):
        return date.fromisoformat(value)
    raise TypeError("ожидается объект date или строка в формате YYYY-MM-DD")


def group_consecutive_days(dates):
    if not dates:
        return []
    ordered = sorted(_to_date(d) for d in dates)
    groups = []
    current = [ordered[0]]
    for day in ordered[1:]:
        if day == current[-1] + timedelta(days=1):
            current.append(day)
        else:
            groups.append(current)
            current = [day]
    groups.append(current)
    return groups


def find_next_due_date(start_date, interval_days):
    if interval_days <= 0:
        raise ValueError("интервал должен быть положительным")
    return start_date + timedelta(days=interval_days)


def build_schedule(dates, interval_days, start_date):
    groups = group_consecutive_days(dates)
    if not groups:
        return []
    first_day = groups[0][0]
    return [find_next_due_date(first_day, interval_days) for _ in groups]


def remind_if_due(schedule_dates, today=None):
    if today is None:
        today = date.today()
    reminders = []
    for due in schedule_dates:
        if due <= today:
            reminders.append(due)
    return reminders


def days_until(due_date, today=None):
    if today is None:
        today = date.today()
    return (due_date - today).days


def upcoming_reminders(schedule_dates, days_ahead=7, today=None):
    if today is None:
        today = date.today()
    horizon = today + timedelta(days=days_ahead)
    return [due for due in schedule_dates if today <= due <= horizon]
