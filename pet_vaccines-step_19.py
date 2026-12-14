# === Stage 19: Смена статуса ===
# Project: PetVaccines
from datetime import date


class Pet:
    """Питомец со схемой прививок и историей статусов."""

    def __init__(self, name, kind, birth_date, weight):
        self.name = name
        self.kind = kind
        self.birth_date = birth_date
        self.weight = weight
        self.status = "healthy"
        self.status_history = []

    @property
    def age_in_days(self):
        return (date.today() - self.birth_date).days

    def set_status(self, new_status, reason):
        allowed_transitions = {
            "healthy": {"quarantine", "vaccinating", "recovered"},
            "quarantine": {"healthy", "vaccinating"},
            "vaccinating": {"healthy", "quarantine"},
            "recovered": {"healthy"},
            "deceased": set(),
        }
        if new_status not in allowed_transitions.get(self.status, set()):
            raise ValueError(
                f"Недопустимый переход: {self.status} -> {new_status}"
            )
        self.status = new_status
        self.status_history.append(
            {"date": date.today(), "from": self.status,
             "to": new_status, "reason": reason}
        )
        return self.status
