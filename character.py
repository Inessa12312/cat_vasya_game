import math
from unit import Unit


class Character(Unit):
    """Персонаж игрока с выбором класса (воин, маг, охотник)."""

    VALID_CLASSES = {'warrior', 'mage', 'hunter'}

    def __init__(self, strength: int, dexterity: int, constitution: int,
                 wisdom: int, intelligence: int, charisma: int,
                 character_class: str) -> None:
        super().__init__(strength, dexterity, constitution,
                         wisdom, intelligence, charisma)

        if character_class not in self.VALID_CLASSES:
            raise ValueError(f"Недопустимый класс: {character_class}. "
                             f"Допустимы: {self.VALID_CLASSES}")

        self.character_class = character_class
        self.max_health = self.calculate_max_health()
        self.current_health = self.max_health
        self.damage = self.calculate_damage()
        self.defense = self.calculate_defense()
        self.max_mana = self.calculate_max_mana()
        self.mana = self.max_mana

    # ========== Реализация абстрактных методов Unit ==========

    def calculate_max_health(self) -> int:
        # телосложение * 10 + сила / 2
        return self.constitution * 10 + self.strength // 2

    def calculate_damage(self) -> int:
        cls = self.character_class
        if cls == 'warrior':
            return math.floor(self.strength * 2.2 + self.constitution // 3)
        elif cls == 'mage':
            return math.floor(self.intelligence * 2.5 + self.wisdom // 2)
        elif cls == 'hunter':
            return math.floor(self.dexterity * 1.9 + self.strength // 3)
        return 0

    def calculate_defense(self) -> int:
        cls = self.character_class
        if cls == 'warrior':
            return math.floor(self.constitution * 1.8 + self.strength // 4)
        elif cls == 'mage':
            return math.floor(self.wisdom * 1.3 + self.intelligence // 6)
        elif cls == 'hunter':
            return math.floor(self.dexterity * 1.6 + self.constitution // 5)
        return 0

    # ========== Мана и магия ==========

    def calculate_max_mana(self) -> int:
        cls = self.character_class
        if cls == 'warrior':
            return self.intelligence + self.strength // 2
        elif cls == 'mage':
            return self.intelligence * 3 + self.wisdom
        elif cls == 'hunter':
            return math.floor(self.dexterity * 1.5 + self.wisdom // 2)
        return 0