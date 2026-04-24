import functools
import time
from collections.abc import Callable


def spell_timer(func: Callable) -> Callable:

    @functools.wraps(func)
    def timed_wrapper(*positional_args, **keyword_args):
        print(f"Casting {func.__name__}...")
        start_time = time.time()
        original_result = func(*positional_args, **keyword_args)
        elapsed_seconds = time.time() - start_time
        print(f"Spell completed in {elapsed_seconds:.3f} seconds")
        return original_result

    return timed_wrapper


def power_validator(min_power: int) -> Callable:

    def decorator(spell_func: Callable) -> Callable:
        @functools.wraps(spell_func)
        def validated_wrapper(*positional_args, **keyword_args):
            """Check power before forwarding the call."""

            power_level = next(
                (arg for arg in positional_args if isinstance(arg, int)),
                keyword_args.get("power"),
            )
            if power_level is None or power_level < min_power:
                return "Insufficient power for this spell"
            return spell_func(*positional_args, **keyword_args)

        return validated_wrapper

    return decorator


def retry_spell(max_attempts: int) -> Callable:

    def decorator(spell_func: Callable) -> Callable:
        @functools.wraps(spell_func)
        def retry_wrapper(*positional_args, **keyword_args):
            """Attempt the spell up to max_attempts times."""
            for attempt_number in range(1, max_attempts + 1):
                try:
                    return spell_func(*positional_args, **keyword_args)
                except Exception:
                    print(
                        f"Spell failed, retrying... "
                        f"(attempt {attempt_number}/{max_attempts})"
                    )
            return f"Spell casting failed after {max_attempts} attempts"

        return retry_wrapper

    return decorator


class MageGuild:

    @staticmethod
    def validate_mage_name(name: str) -> bool:

        name_is_long_enough = len(name) >= 3
        name_contains_only_letters_and_spaces = all(
            character.isalpha() or character == " " for character in name
        )
        return name_is_long_enough and name_contains_only_letters_and_spaces

    @power_validator(min_power=10)
    def cast_spell(self, power: int, spell_name: str) -> str:

        return f"Successfully cast {spell_name} with {power} power"


if __name__ == "__main__":
    print("Testing spell timer...")

    @spell_timer
    def fireball() -> str:
        time.sleep(0.1)
        return "Fireball cast!"

    timer_result = fireball()
    print(f"Result: {timer_result}")

    print("\nTesting retrying spell...")
    attempt_counter = {"count": 0}

    @retry_spell(max_attempts=3)
    def unstable_spell() -> str:
        attempt_counter["count"] += 1
        raise RuntimeError("Magical instability!")

    failure_message = unstable_spell()
    print(failure_message)

    success_on_attempt = {"count": 0}

    @retry_spell(max_attempts=3)
    def waaaagh_spell() -> str:
        success_on_attempt["count"] += 1
        if success_on_attempt["count"] < 3:
            raise RuntimeError("Not enough WAAAAGH yet!")
        return "Waaaaaaagh spelled !"

    print(
        retry_spell(max_attempts=3)(
            waaaagh_spell.__wrapped__
            if hasattr(waaaagh_spell, "__wrapped__")
            else waaaagh_spell
        )()
    )

    tries = {"n": 0}

    @retry_spell(max_attempts=3)
    def eventually_works() -> str:
        tries["n"] += 1
        if tries["n"] < 3:
            raise ValueError("Not yet!")
        return "Waaaaaaagh spelled !"

    print(eventually_works())

    print("\nTesting MageGuild...")
    guild = MageGuild()

    print(MageGuild.validate_mage_name("Gandalf"))
    print(MageGuild.validate_mage_name("X2"))

    print(guild.cast_spell(15, "Lightning"))
    print(guild.cast_spell(5, "Lightning"))
