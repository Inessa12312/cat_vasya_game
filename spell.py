from abc import ABC, abstractmethod


class Spell(ABC):
    """Абстрактный класс заклинания."""

    def __init__(self, name: str, damage: int, mana_cost: int) -> None:
        self.name = name
        self.damage = damage
        self.mana_cost = mana_cost

    @abstractmethod
    def cast(self) -> int:
        """Возвращает урон от заклинания."""
        pass


class Fireball(Spell):
    def cast(self) -> int:
        return self.damage


class IceLance(Spell):
    def cast(self) -> int:
        return self.damage


class LightningBolt(Spell):
    def cast(self) -> int:
        return self.damage