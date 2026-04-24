from typing import Tuple
from ex0 import FlameFactory, AquaFactory, CreatureFactory, Creature
from ex1 import HealingCreatureFactory, TransformCreatureFactory
from ex2 import (
    NormalStrategy,
    AggressiveStrategy,
    DefensiveStrategy,
    BattleStrategy,
)


def battle(combos: list[Tuple[CreatureFactory, BattleStrategy]]) -> None:
    try:
        if not isinstance(combos, list):
            raise Exception("Invalid argument was passed - expected list")
        for combo in combos:
            creature, strategy = combo
            if not isinstance(creature, CreatureFactory) or not isinstance(
                strategy, BattleStrategy
            ):
                raise Exception(
                    "Wrong objects were passed, "
                    "allowed: CreatureFactory and BattleStrategy"
                )
        if len(combos) < 2 or len(combos) > 16:
            raise Exception(
                f"Cannot start a tournament with less than two opponents or "
                f"more than sixteen opponents - {len(combos)} were assigned"
            )

        print("* Battle *")
        factory_1, strategy_1 = combos[0]
        factory_2, strategy_2 = combos[1]
        opponent_1: Creature = factory_1.create_base()
        opponent_2: Creature = factory_2.create_base()
        print(opponent_1.describe())
        print(" vs.")
        print(opponent_2.describe())
        print(" now fight!")
        strategy_1.act(opponent_1)
        strategy_2.act(opponent_2)
        print()
        if len(combos) > 2:
            combos.pop(0)
            battle(combos)

    except Exception as e:
        print(e)


def main() -> None:
    flameling = FlameFactory()
    healing = HealingCreatureFactory()
    aquabub = AquaFactory()
    shiftling = TransformCreatureFactory()
    normal = NormalStrategy()
    aggressive = AggressiveStrategy()
    defensive = DefensiveStrategy()
    first_battle = [(flameling, normal), (healing, defensive)]
    second_battle = [(flameling, aggressive), (healing, defensive)]
    third_battle = [
        (aquabub, normal),
        (healing, defensive),
        (shiftling, aggressive)
    ]

    print("Tournament 0 (basic)")
    print("[ (Flameling+Normal), (Healing+Defensive) ]")
    print("*** Tournament ***")
    print(f"{len(first_battle)} opponents involved\n")
    battle(first_battle)

    print("Tournament 1 (error)")
    print("[ (Flameling+Aggressive), (Healing+Defensive) ]")
    print("*** Tournament ***")
    print(f"{len(second_battle)} opponents involved\n")
    battle(second_battle)

    print("Tournament 2 (multiple)")
    print("[ (Aquabub+Normal), (Healing+Defensive), (Transform+Aggressive) ]")
    print("*** Tournament ***")
    print(f"{len(third_battle)} opponents involved\n")
    battle(third_battle)


if __name__ == "__main__":
    main()
