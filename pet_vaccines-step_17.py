# === Stage 17: Избранное ===
# Project: PetVaccines
import datetime


class Pet:
    def __init__(self, name, kind, birth_date, weight):
        self.name = name
        self.kind = kind
        self.birth_date = birth_date
        self.weight = weight
        self.is_favorite = False

    def __repr__(self):
        return f"Pet(name={self.name!r}, kind={self.kind!r}, " \
               f"birth_date={self.birth_date!r}, weight={self.weight})"


class FavoriteManager:
    def __init__(self):
        self._favorites = []

    def add_favorite(self, pet):
        if pet in self._favorites:
            return
        pet.is_favorite = True
        self._favorites.append(pet)

    def remove_favorite(self, pet):
        if pet in self._favorites:
            pet.is_favorite = False
            self._favorites.remove(pet)

    def is_favorite(self, pet):
        return pet in self._favorites

    def favorites(self):
        return list(self._favorites)


def main():
    manager = FavoriteManager()
    pets = []

    def make_pet():
        name = input("Кличка: ").strip()
        kind = input("Вид: ").strip()
        birth = input("Дата рождения (YYYY-MM-DD): ").strip()
        weight = input("Вес (кг): ").strip()
        if birth:
            birth_date = datetime.date.fromisoformat(birth)
        else:
            birth_date = None
        pet = Pet(name, kind, birth_date, weight)
        pets.append(pet)
        print(f"Добавлен питомец {name!r}.")
        return pet

    while True:
        print("\nМеню:")
        print("1. Добавить питомца")
        print("2. Избранные питомцы")
        print("3. Выход")
        choice = input("Выбор: ").strip()

        if choice == "1":
            make_pet()
        elif choice == "2":
            manager.favorites()
            if manager.favorites():
                for i, pet in enumerate(manager.favorites(), start=1):
                    print(f"{i}. {pet.name} ({pet.kind})")
            else:
                print("Нет избранных питомцев.")
        elif choice == "3":
            print("Пока!")
            break
        else:
            print("Неверный выбор.")


if __name__ == "__main__":
    main()
