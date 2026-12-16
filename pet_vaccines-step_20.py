# === Stage 20: История изменений ===
# Project: PetVaccines
class PetHistoryEntry:
    def __init__(self, date, change_type, description):
        self.date = date
        self.change_type = change_type
        self.description = description

    def __repr__(self):
        return (
            f"PetHistoryEntry(date={self.date}, "
            f"change_type={self.change_type}, "
            f"description={self.description!r})"
        )


class Pet:
    def __init__(self, name, kind, birth_date, weight):
        self.name = name
        self.kind = kind
        self.birth_date = birth_date
        self.weight = weight
        self.history = []

    def add_history(self, date, change_type, description):
        entry = PetHistoryEntry(date, change_type, description)
        self.history.append(entry)
        return entry

    def get_history(self):
        return list(self.history)

    def update_weight(self, new_weight):
        date = datetime.now().strftime("%Y-%m-%d")
        entry = self.add_history(date, "weight", f"Вес изменён на {new_weight}")
        self.weight = new_weight
        return entry

    def update_info(self, field, value):
        date = datetime.now().strftime("%Y-%m-%d")
        entry = self.add_history(date, "info", f"{field} изменён на {value}")
        setattr(self, field, value)
        return entry

    def __repr__(self):
        history = [
            f"{e.date} [{e.change_type}]: {e.description}"
            for e in reversed(self.history)
        ]
        return (
            f"Pet(name={self.name!r}, kind={self.kind!r}, "
            f"birth_date={self.birth_date!r}, weight={self.weight}, "
            f"history={history})"
        )
