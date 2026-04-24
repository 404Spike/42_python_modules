from abc import ABC, abstractmethod
from typing import cast
from ex0 import Creature
from ex1 import TransformCapability, HealCapability


class BattleStrategy(ABC):
    @abstractmethod
    def act(self, creature: Creature) -> None:
        pass

    @abstractmethod
    def is_valid(self, creature: Creature) -> bool:
        pass


class NormalStrategy(BattleStrategy):
    def act(self, creature: Creature) -> None:
        if not self.is_valid(creature):
            raise Exception(f"{creature.name} is not a valid Creature")
        else:
            print(creature.attack())

    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, Creature)


class AggressiveStrategy(BattleStrategy):
    def act(self, creature: Creature) -> None:
        if not self.is_valid(creature):
            raise Exception(
                f"Battle error, aborting tournament: Invalid "
                f"Creature '{creature.name}' for this aggressive strategy"
            )
        else:
            c = cast(TransformCapability, creature)
            print(c.transform())
            print(creature.attack())
            print(c.revert())

    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, TransformCapability)


class DefensiveStrategy(BattleStrategy):
    def act(self, creature: Creature) -> None:
        if not self.is_valid(creature):
            raise Exception(
                f"Battle error, aborting tournament: Invalid "
                f"Creature '{creature.name}' for this defensive strategy"
            )
        else:
            print(creature.attack())
            c = cast(HealCapability, creature)
            print(c.heal())

    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, HealCapability)
