# === Stage 18: Статусы записей ===
# Project: PetVaccines
import datetime


class PetLifeStatus:
    NEWBORN = "newborn"
    VACCINATED = "vaccinated"
    RECOVERED = "recovered"
    CRITICAL = "critical"
    DECEASED = "deceased"


def allowed_transitions(status):
    transitions = {
        PetLifeStatus.NEWBORN: [
            PetLifeStatus.VACCINATED,
            PetLifeStatus.CRITICAL,
        ],
        PetLifeStatus.VACCINATED: [
            PetLifeStatus.RECOVERED,
            PetLifeStatus.CRITICAL,
        ],
        PetLifeStatus.RECOVERED: [
            PetLifeStatus.VACCINATED,
        ],
        PetLifeStatus.CRITICAL: [
            PetLifeStatus.RECOVERED,
            PetLifeStatus.DECEASED,
        ],
        PetLifeStatus.DECEASED: [],
    }
    return transitions.get(status, [])


def is_valid_transition(from_status, to_status):
    return to_status in allowed_transitions(from_status)


def validate_transition(from_status, to_status):
    if from_status == PetLifeStatus.DECEASED:
        return False, "питомец в статусе deceased не может переходить дальше"
    if to_status == PetLifeStatus.DECEASED and from_status == PetLifeStatus.VACCINATED:
        return False, "питомец не может перейти в deceased из vaccinated"
    if is_valid_transition(from_status, to_status):
        return True, None
    return False, f"переход из {from_status} в {to_status} не допустим"


def status_history():
    history = []
    history.append((PetLifeStatus.NEWBORN, datetime.date.today()))
    return history


def next_status(current_status):
    transitions = allowed_transitions(current_status)
    if not transitions:
        return None
    return transitions[0]
