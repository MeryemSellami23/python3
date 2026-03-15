import sys


def main() -> None:
    input_args = sys.argv

    print("=== Player Score Analytics ===")

    if len(input_args) == 1:
        print(f"No scores provided. Usage: python3"
              f"{input_args[0]} <score1> <score2> ...")
        return

    scores = []

    try:

        for item in input_args[1:]:
            scores += [int(item)]
        total_players = len(scores)
        total_sum = sum(scores)
        average = total_sum / total_players
        high_score = max(scores)
        low_score = min(scores)
        score_range = high_score - low_score

        print(f"Scores processed: {scores}")
        print(f"Total players: {total_players}")
        print(f"Total score: {total_sum}")
        print(f"Average score: {average:.01f}")
        print(f"High score: {high_score}")
        print(f"Low score: {low_score}")
        print(f"Score range: {score_range}")
    except ValueError:
        print(f"oops, I typed '{item}' instaed of a number !!!")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(e)
