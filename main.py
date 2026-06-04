from character import Character
from spell import Fireball, IceLance, LightningBolt


def main():
    # Создаём воина
    warrior = Character(18, 12, 16, 8, 10, 10, 'warrior')
    print(f"Воин: HP={warrior.max_health}, урон={warrior.damage}, защита={warrior.defense}, мана={warrior.mana}")

    # Создаём мага
    mage = Character(6, 12, 8, 18, 20, 15, 'mage')
    print(f"Маг: HP={mage.max_health}, урон={mage.damage}, защита={mage.defense}, мана={mage.mana}")

    # Добавляем заклинания магу
    mage.add_spell(Fireball("Огненный шар", 35, 15))
    mage.add_spell(IceLance("Ледяное копьё", 25, 10))
    mage.add_spell(LightningBolt("Разряд молнии", 40, 20))

    print("\nМаг использует заклинания:")
    for i in range(len(mage.spells)):
        try:
            damage = mage.cast_spell(i)
            print(f"  {mage.spells[i].name}: урон {damage}, осталось маны {mage.mana}")
        except ValueError as e:
            print(f"  Ошибка: {e}")


if __name__ == "__main__":
    main()