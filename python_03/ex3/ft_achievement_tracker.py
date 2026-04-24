if __name__ == "__main__":
    print("=== Achievement Tracker System ===\n")
    alice = {"first_kill", "first_kill",
             "level_10", "treasure_hunter", "speed_demon"}
    bob = {"first_kill", "first_kill", "level_10", "boss_slayer", "collector"}
    charlie = {
        "level_10",
        "level_10",
        "treasure_hunter",
        "boss_slayer",
        "speed_demon",
        "perfectionist",
    }

    print(f"Player alice achievements: {alice}")
    print(f"Player bob achievements: {bob}")
    print(f"Player charlie achievements: {charlie}")

    print("\n=== Achievement Analytics ===")
    unique_achievements = alice.union(bob, charlie)

    print("All unique achievements:", unique_achievements)
    print("Total unique achievements:", len(unique_achievements))

    common = alice.intersection(bob, charlie)

    union_one = bob.union(charlie)
    union_two = alice.union(charlie)
    union_three = alice.union(bob)

    diff_one = alice.difference(union_one)
    diff_two = bob.difference(union_two)
    diff_three = charlie.difference(union_three)

    rare = diff_one.union(diff_two, diff_three)

    print(f"\nCommon to all players: {common}")
    print(f"Rare achievements (1 player): {rare}\n")
    print(f"Alice vs Bob common: {alice.intersection(bob)}")
    print(f"Alice unique: {alice.difference(bob)}")
    print(f"Bob unique: {bob.difference(alice)}")
