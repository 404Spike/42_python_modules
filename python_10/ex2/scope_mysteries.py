from collections.abc import Callable
from typing import Any


def mage_counter() -> Callable:
    call_count = 0

    def increment_and_get() -> int:
        nonlocal call_count
        call_count += 1
        return call_count

    return increment_and_get


def spell_accumulator(initial_power: int) -> Callable:
    running_total = initial_power

    def add_power(amount: int) -> int:
        nonlocal running_total
        running_total += amount
        return running_total

    return add_power


def enchantment_factory(enchantment_type: str) -> Callable:
    def apply_enchantment(item_name: str) -> str:
        return f"{enchantment_type} {item_name}"

    return apply_enchantment


def memory_vault() -> dict[str, Callable]:
    private_storage: dict = {}

    def store_memory(key: str, value: Any) -> None:
        private_storage[key] = value

    def recall_memory(key: str):
        return private_storage.get(key, "Memory not found")

    return {"store": store_memory, "recall": recall_memory}


if __name__ == "__main__":
    print("Testing mage counter...")
    counter_a = mage_counter()
    counter_b = mage_counter()

    print(f"counter_a call 1: {counter_a()}")
    print(f"counter_a call 2: {counter_a()}")
    print(f"counter_b call 1: {counter_b()}")

    print("\nTesting spell accumulator...")
    energy_pool = spell_accumulator(100)
    print(f"Base 100, add 20: {energy_pool(20)}")
    print(f"Base 100, add 30: {energy_pool(30)}")

    print("\nTesting enchantment factory...")
    flame_enchant = enchantment_factory("Flaming")
    frost_enchant = enchantment_factory("Frozen")
    print(flame_enchant("Sword"))
    print(frost_enchant("Shield"))

    print("\nTesting memory vault...")
    vault = memory_vault()
    stored_key = "secret"
    stored_value = 42
    vault["store"](stored_key, stored_value)
    print(f"Store '{stored_key}' = {stored_value}")
    print(f"Recall '{stored_key}': {vault['recall'](stored_key)}")
    print(f"Recall 'unknown': {vault['recall']('unknown')}")
