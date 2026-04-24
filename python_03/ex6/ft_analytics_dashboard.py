class Player:
    def __init__(
        self, name: str, score: int, status: str, region: str, achvmnts: set
    ) -> None:
        self.name = name
        self.score = score
        self.status = status
        self.region = region
        self.ach = achvmnts


def ft_top_stats(players: list, scores: list) -> str:
    top = [p for p in players if p.score == max(scores)]
    m = (f"{top[0].name} ({top[0].score} points, {len(top[0].ach)} "
         f"achievements)")
    return m


if __name__ == "__main__":
    print("=== Game Analytics Dashboard ===\n")

    alice_achievements = {
        "first_kill",
        "level_10",
        "boss_slayer",
        "treasure_hunter",
        "speed_demon",
    }
    bob_achievements = {"first_kill", "level_10", "collector"}
    charlie_achievements = {
        "level_10",
        "treasure_hunter",
        "boss_slayer",
        "speed_demon",
        "perfectionist",
        "collector",
        "first_kill",
    }
    diana_achievements = {x for x in []}
    alice = Player("alice", 2300, "active", "north", alice_achievements)
    charlie = Player("charlie", 2150, "active", "east", charlie_achievements)
    diana = Player("diana", 2050, "inactive", "west", diana_achievements)
    bob = Player("bob", 1800, "active", "central", bob_achievements)
    players = [alice, bob, charlie, diana]

    print("=== List Comprehension Examples ===")
    high_scores = [player.name for player in players if player.score > 2000]
    scores_doubled = [player.score * 2 for player in players]
    active_players = [p.name for p in players if p.status == "active"]
    print("High scorers (>2000):", high_scores)
    print("Scores doubled:", scores_doubled)
    print("Active players:", active_players)

    print("\n=== Dict Comprehension Examples ===")
    player_scores = {p.name: p.score for p in players if len(p.ach) > 0}
    score_categories = {
        "high": len([p for p in players if p.score >= 2000]),
        "medium": len([p for p in players if 2000 <= p.score < 2300]),
        "low": len([p for p in players if p.score < 2000]),
    }
    ach_count = {p.name: len(p.ach) for p in players if len(p.ach) > 0}
    print("Player scores:", player_scores)
    print("Score categories:", score_categories)
    print("Achievement counts:", ach_count)

    print("\n=== Set Comprehension Examples ===")
    unique_players = {player.name for player in players}
    unique_achievements = {ach for p in players for ach in p.ach}
    active_regions = {p.region for p in players if p.status == "active"}
    print("Unique players:", unique_players)
    print("Unique achievements:", unique_achievements)
    print("Active regions:", active_regions)

    print("\n=== Combined Analysis ===")
    total_players = len(players)
    total_unique_achievements = len(unique_achievements)
    scores = [p.score for p in players]
    average_score = sum(scores) / total_players
    top = ft_top_stats(players, scores)
    print("Total players:", total_players)
    print("Total unique achievements:", total_unique_achievements)
    print("Average score:", average_score)
    print("Top performer:", top)
