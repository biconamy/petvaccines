# === Stage 25: Скользящее среднее ===
# Project: PetVaccines
from collections import deque


def moving_average(values, window=3):
    if window <= 0:
        raise ValueError("окно должно быть положительным")
    if not values:
        return []
    values = list(values)
    result = []
    for i in range(len(values)):
        start = max(0, i - window + 1)
        slice_values = values[start:i + 1]
        result.append(sum(slice_values) / len(slice_values))
    return result


def trailing_moving_average(values, window=3):
    if window <= 0:
        raise ValueError("окно должно быть положительным")
    if not values:
        return []
    values = list(values)
    result = []
    for i in range(len(values)):
        end = min(len(values), i + window)
        slice_values = values[end - window:end + 1]
        result.append(sum(slice_values) / len(slice_values))
    return result


def median(values):
    if not values:
        return None
    ordered = sorted(values)
    n = len(ordered)
    middle = n // 2
    if n % 2 == 1:
        return ordered[middle]
    return (ordered[middle - 1] + ordered[middle]) / 2


def mean(values):
    if not values:
        return None
    return sum(values) / len(values)


class WeightTracker:
    def __init__(self, initial_weight=None):
        self.measurements = deque()
        if initial_weight is not None:
            self.measurements.append(initial_weight)

    def record(self, weight):
        self.measurements.append(weight)

    def current_average(self, window=3):
        return moving_average(self.measurements, window)[-1] if self.measurements else None

    def trend(self, window=3):
        return trailing_moving_average(self.measurements, window)

    def peak_and_lowest(self):
        if not self.measurements:
            return None, None
        return max(self.measurements), min(self.measurements)
