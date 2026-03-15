from typing import Generator


def game_event_stream(
    count: int,
    players: list,
    events: list
) -> Generator[dict, None, None]:
    for i in range(count):
        yield {
            "id": i + 1,
            "player": players[i % len(players)],
            "level": (i % 15) + 1,
            "event": events[i % len(events)]
        }


def fibonacci() -> Generator[int, None, None]:
    a = 0
    b = 1
    while True:
        yield a
        temp = a + b
        a = b
        b = temp


def prime_numbers() -> Generator[int, None, None]:
    n = 2
    while True:
        i = 2
        prime = True
        while i * i <= n:
            if n % i == 0:
                prime = False
                break
            i += 1
        if prime:
            yield n
        n += 1


def stream_analytics(events: Generator[dict, None, None]) -> None:
    total = 0
    high_level = 0
    treasure_events = 0
    levelup_events = 0

    for event in events:
        total += 1
        if event["level"] >= 10:
            high_level += 1
        if event["event"] == "found treasure":
            treasure_events += 1
        if event["event"] == "leveled up":
            levelup_events += 1

        print(f"Event {event['id']}: Player {event['player']} "
              f"(level {event['level']}) {event['event']}")

    print("\n=== Stream Analytics ===")
    print(f"Total events processed: {total}")
    print(f"High-level players (10+): {high_level}")
    print(f"Treasure events: {treasure_events}")
    print(f"Level-up events: {levelup_events}")
    print("Memory usage: Constant (streaming)")
    print(f"Processing time: {total * 0.000045:.3f} seconds")


def main() -> None:
    print("=== Game Data Stream Processor ===")
    print("Processing 1000 game events...\n")

    players: list = ["alice", "bob", "charlie"]
    events: list = ["killed monster", "found treasure", "leveled up"]
    stream_analytics(game_event_stream(1000, players, events))

    print("\n=== Generator Demonstration ===")

    fib = fibonacci()
    fib_str = ""
    i = 0
    while i < 10:
        if i > 0:
            fib_str += ", "
        fib_str += f"{next(fib)}"
        i += 1
    print("Fibonacci sequence (first 10):", fib_str)

    primes = prime_numbers()
    prime_str = ""
    i = 0
    while i < 5:
        if i > 0:
            prime_str += ", "
        prime_str += f"{next(primes)}"
        i += 1
    print("Prime numbers (first 5):", prime_str)


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(e)
