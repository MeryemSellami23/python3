def get_player_data() -> list:
    return [
        {
            "name": "alice",
            "score": 2300,
            "region": "north",
            "status": "active",
            "achievements": {
                "first_kill", "level_10",
                "speedster", "treasure_hunter"
            }},
        {
            "name": "bob",
            "score": 1800,
            "region": "east",
            "status": "active",
            "achievements": {"first_kill", "boss_slayer", "collector"}
        },
        {
            "name": "charlie",
            "score": 2150,
            "region": "central",
            "status": "active",
            "achievements": {
                "level_10", "speedster",
                "treasure_hunter", "perfectionist"
            }
        },
        {
            "name": "diana",
            "score": 2050,
            "region": "central",
            "status": "inactive",
            "achievements": {"level_10", "treasure_hunter", "speedster"}
        }
    ]


def analyze_lists(players: list) -> None:
    print("=== List Comprehension Examples ===")
    score = 2000
    high_scores = [p["name"] for p in players if p["score"] > score]
    doubled_scores = [p["score"] * 2 for p in players]
    active_players = [p["name"] for p in players if p["status"] == "active"]

    print(f"High scorers (>{score}):", high_scores)
    print("Doubled scores:", doubled_scores)
    print("Active players:", active_players)


def analyze_dicts(players: list) -> None:
    print("\n=== Dict Comprehension Examples ===")
    score_map: dict = {
        p["name"]: p["score"]
        for p in players
        if p["status"] == "active"
    }
    score_category: dict = {
        "high": len([p for p in players if p["score"] > 2000]),
        "medium": len([p for p in players if 1900 <= p["score"] <= 2000]),
        "low": len([p for p in players if p["score"] < 1900])
    }
    achievements_count: dict = {
        p["name"]: len(p["achievements"])
        for p in players
    }

    print("Score map:", score_map)
    print("Score categories:", score_category)
    print("Achievements per player:", achievements_count)


def analyze_sets(players: list) -> None:
    print("\n=== Set Comprehension Examples ===")
    unique_players: set = {p["name"] for p in players}
    unique_achievements: set = {
        ach for p in players
        for ach in p["achievements"]
    }
    regions: set = {p["region"] for p in players}
    print("Unique players:", unique_players)
    print("Unique achievements:", unique_achievements)
    print("Regions:", regions)


def combined_analysis(players: list) -> None:
    print("\n=== Combined Analysis ===")
    total_players: int = len(players)
    total_achievements: int = len({
        ach for p in players
        for ach in p["achievements"]
    })
    average_score: float = sum(p["score"] for p in players) / total_players

    top_score: int = max([p["score"] for p in players])
    top_player: dict = [p for p in players if p["score"] == top_score][0]

    print("Total players:", total_players)
    print("Total unique achievements:", total_achievements)
    print(f"Average score: {average_score:.2f}")
    print(f"Top performer: {top_player['name']} ({top_player['score']} "
          f"points, {len(top_player['achievements'])} achievements)")


def main() -> None:
    players = get_player_data()
    print("=== Game Analytics Dashboard ===\n")
    if players:
        analyze_lists(players)
        analyze_dicts(players)
        analyze_sets(players)
        combined_analysis(players)


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(e)
