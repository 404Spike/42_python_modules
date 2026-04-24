import functools
import operator
from collections.abc import Callable
from typing import Any


def spell_reducer(spells: list[int], operation: str) -> int:
    if not spells:
        return 0

    operation_dispatch: dict[str, Callable] = {
        "add": operator.add,
        "multiply": operator.mul,
        "max": lambda accumulated, current: (
            accumulated if accumulated > current else current
        ),
        "min": lambda accumulated, current: (
            accumulated if accumulated < current else current
        ),
    }

    if operation not in operation_dispatch:
        raise ValueError(
            f"Unknown operation '{operation}'. "
            f"Supported: {list(operation_dispatch.keys())}"
        )

    chosen_operator = operation_dispatch[operation]
    return functools.reduce(chosen_operator, spells)


def partial_enchanter(base_enchantment: Callable) -> dict[str, Callable]:
    power = 50

    fire_enchant = functools.partial(base_enchantment, power, "fire")
    ice_enchant = functools.partial(base_enchantment, power, "ice")
    thunder_enchant = functools.partial(base_enchantment, power, "thunder")

    return {
        "fire": fire_enchant,
        "ice": ice_enchant,
        "thunder": thunder_enchant,
    }


@functools.lru_cache(maxsize=None)
def memoized_fibonacci(n: int) -> int:
    if n <= 0:
        return 0
    if n == 1:
        return 1
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def spell_dispatcher() -> Callable[[Any], str]:
    @functools.singledispatch
    def cast_spell(spell_input: Any) -> str:
        """Fallback handler for types that have no specific registration."""
        return "Unknown spell type"

    @cast_spell.register(int)
    def _handle_damage(damage_value: int) -> str:
        """Cast a raw damage spell whose power equals the integer."""
        return f"Damage spell: {damage_value} damage"

    @cast_spell.register(str)
    def _handle_enchantment(enchantment_name: str) -> str:
        """Apply a named enchantment spell."""
        return f"Enchantment: {enchantment_name}"

    @cast_spell.register(list)
    def _handle_multi_cast(spell_list: list) -> str:
        """Cast multiple spells in one action."""
        return f"Multi-cast: {len(spell_list)} spells"

    return cast_spell


if __name__ == "__main__":
    print("Testing spell reducer...")
    power_levels = [10, 20, 30, 40]
    print(f"Sum: {spell_reducer(power_levels, 'add')}")
    print(f"Product: {spell_reducer(power_levels, 'multiply')}")
    print(f"Max: {spell_reducer(power_levels, 'max')}")

    print("\nTesting partial enchanter...")

    def base_enchant(power: int, element: str, target: str) -> str:
        return f"{element} enchantment (power {power}) applied to {target}"

    element_variants = partial_enchanter(base_enchant)
    print(element_variants["fire"]("Sword"))
    print(element_variants["ice"]("Shield"))
    print(element_variants["thunder"]("Bow"))

    print("\nTesting memoized fibonacci...")
    for fibonacci_index in [0, 1, 10, 15]:
        print(f"Fib({fibonacci_index}): {memoized_fibonacci(fibonacci_index)}")

    print("\nTesting spell dispatcher...")
    cast = spell_dispatcher()
    print(cast(42))
    print(cast("fireball"))
    print(cast(["fire", "ice", "thunder"]))
    print(cast(3.14))
