def main() -> None:
    print("=== Achievement Tracker System ===\n")
    alice = set(['first_kill', 'level_10', 'treasure_hunter', 'speed_demon'])
    bob = set(['first_kill', 'level_10', 'boss_slayer', 'collector'])
    charlie = set(['level_10', 'treasure_hunter', 'boss_slayer',
                   'speed_demon', 'perfectionist'])

    print(f"Player alice achievements: {alice}")
    print(f"Player bob achievements: {bob}")
    print(f"Player charlie achievements: {charlie}")

    print("\n=== Achievement Analytics ===")
    all_achievement = alice.union(bob).union(charlie)
    print(f"All unique achievements: {all_achievement}")
    print("Total unique achievements: ", len(all_achievement))

    common_all = alice.intersection(bob).intersection(charlie)
    print("\nCommon to all players: ", common_all)

    rare = set()
    for achievemnt in all_achievement:
        count = 0
        if achievemnt in alice:
            count += 1
        if achievemnt in bob:
            count += 1
        if achievemnt in charlie:
            count += 1
        if count == 1:
            rare.add(achievemnt)
    print("Rare achievements (1 player): ", rare)

    alice_bob_common = alice.intersection(bob)
    print("\nAlice vs Bob common: ", alice_bob_common)

    alice_unique = alice.difference(bob)
    print("Alice unique: ", alice_unique)

    bob_unique = bob.difference(alice)
    print("Bob unique: ", bob_unique)


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(e)
