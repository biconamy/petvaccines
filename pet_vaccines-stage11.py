# === Stage 11: Теги ===
# Project: PetVaccines
from datetime import date


class TagError(Exception):
    pass


class PetTags:
    def __init__(self, tags=None):
        self._tags = set(tags or ())

    def add(self, tag):
        tag = tag.strip()
        if not tag:
            raise TagError("Тег не может быть пустым")
        self._tags.add(tag)

    def remove(self, tag):
        return self._tags.discard(tag)

    def has(self, tag):
        return tag in self._tags

    def __contains__(self, tag):
        return self.has(tag)

    def __iter__(self):
        return iter(self._tags)

    def __len__(self):
        return len(self._tags)


class Pet:
    def __init__(self, name, animal_type, birth_date, weight):
        self.name = name
        self.animal_type = animal_type
        self.birth_date = birth_date
        self.weight = weight
        self.tags = PetTags()

    def add_tag(self, tag):
        self.tags.add(tag)

    def remove_tag(self, tag):
        self.tags.remove(tag)

    def find_by_tag(self, tag):
        if self.tags.has(tag):
            return self
        return None
