def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    return sorted(
        artifacts,
        key=lambda artifact: artifact["power"],
        reverse=True
    )


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    return list(filter(lambda mage: mage["power"] >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda spell_name: f"* {spell_name} *", spells))


def mage_stats(mages: list[dict]) -> dict:
    highest_power = max(mages, key=lambda mage: mage["power"])["power"]
    lowest_power = min(mages, key=lambda mage: mage["power"])["power"]
    total_power = sum(map(lambda mage: mage["power"], mages))
    average_power = round(total_power / len(mages), 2)

    return {
        "max_power": highest_power,
        "min_power": lowest_power,
        "avg_power": average_power,
    }


if __name__ == "__main__":
    sample_artifacts = [
        {"name": "Crystal Orb", "power": 85, "type": "arcane"},
        {"name": "Fire Staff", "power": 92, "type": "fire"},
        {"name": "Shadow Dagger", "power": 70, "type": "shadow"},
        {"name": "Thunder Bow", "power": 78, "type": "lightning"},
    ]

    sample_mages = [
        {"name": "Alex", "power": 95, "element": "fire"},
        {"name": "Jordan", "power": 60, "element": "water"},
        {"name": "Riley", "power": 80, "element": "earth"},
        {"name": "Morgan", "power": 45, "element": "wind"},
    ]
    sample_spells = ["fireball", "heal", "shield"]

    print("Testing artifact sorter...")
    sorted_artifacts = artifact_sorter(sample_artifacts)
    strongest = sorted_artifacts[0]
    second_strongest = sorted_artifacts[1]
    print(
        f"{strongest['name']} ({strongest['power']} power) "
        f"comes before {second_strongest['name']} "
        f"({second_strongest['power']} power)"
    )

    print("\nTesting spell transformer...")
    decorated_spells = spell_transformer(sample_spells)
    print(" ".join(decorated_spells))

    print("\nTesting power filter...")
    powerful_mages = power_filter(sample_mages, min_power=75)
    print(f"Mages with power >= 75: "
          f"{[mage['name'] for mage in powerful_mages]}")

    print("\nTesting mage stats")
    mage_st = mage_stats(sample_mages)
    for key, value in mage_st.items():
        if key == "max_power":
            print(f"- The maximum power is {value}")
        elif key == "max_power":
            print(f"- The minimum power is {value}")
        else:
            print(f"- The average power is {value}")
