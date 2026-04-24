from collections.abc import Callable


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    def combined_spell(target: str, power: int) -> tuple:
        first_result = spell1(target, power)
        second_result = spell2(target, power)
        return (first_result, second_result)

    return combined_spell


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    def amplified_spell(target: str, power: int) -> str:
        amplified_power = power * multiplier
        return base_spell(target, amplified_power)

    return amplified_spell


def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    def gated_spell(target: str, power: int) -> str:
        if condition(power):
            return spell(target, power)
        return "Spell fizzled"

    return gated_spell


def spell_sequence(spells: list[Callable]) -> Callable:
    def execute_sequence(target: str, power: int) -> list:
        return [single_spell(target, power) for single_spell in spells]

    return execute_sequence


if __name__ == "__main__":

    def fireball(target: str, power: int) -> str:
        return f"Fireball hits {target} for {power} damage"

    def heal(target: str, power: int) -> str:
        return f"Heals {target} for {power} HP"

    def shield(target: str, power: int) -> str:
        return f"Shield protects {target} for {power} turns"

    print("Testing spell combiner...")
    double_cast = spell_combiner(fireball, heal)
    fire_result, heal_result = double_cast("Dragon", 10)
    print(
        f"Combined spell: {fire_result.split('for')[0].strip()}, "
        f"{heal_result.split('for')[0].strip()}"
    )

    print("\nTesting power amplifier...")
    base_power = 10
    mega_fireball = power_amplifier(fireball, 3)
    original_output = fireball("Goblin", base_power)
    amplified_output = mega_fireball("Goblin", base_power)
    original_value = int(original_output.split("for ")[1].split(" ")[0])
    amplified_value = int(amplified_output.split("for ")[1].split(" ")[0])
    print(f"Original: {original_value}, Amplified: {amplified_value}")

    print("\nTesting conditional caster...")
    safe_fireball = conditional_caster(lambda power: power >= 20, fireball)
    print(f"Low power (10):  {safe_fireball('Troll', 10)}")
    print(f"High power (50): {safe_fireball('Troll', 50)}")

    print("\nTesting spell sequence...")
    full_combo = spell_sequence([fireball, heal, shield])
    combo_results = full_combo("Dragon", 20)
    for step_result in combo_results:
        print(f"- {step_result}")
