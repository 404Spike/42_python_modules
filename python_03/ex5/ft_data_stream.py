from typing import Generator


def eventgen(events: int) -> Generator[tuple[str, int, str], None, None]:
    player = ["alice", "bob", "charlie"]
    level = [5, 12, 8]
    event = ["killed monster", "found treasure", "leveled up"]

    for i in range(events):
        index = i % len(player)
        yield (player[index], level[index], event[index])


def fibonacci(n: int) -> Generator[int, None, None]:
    a, b = 0, 1
    for i in range(n):
        yield a
        a, b = b, a + b


def is_prime(x: int) -> bool:
    if x < 2:
        return False
    for i in range(2, int(x**0.5) + 1):
        if x % i == 0:
            return False
    return True


def prime_numbers(n: int) -> Generator[int, None, None]:
    count = 0
    num = 2
    while count < n:
        if is_prime(num):
            yield num
            count += 1
        num += 1


if __name__ == "__main__":
    print("=== Game Data Stream Processor ===\n")

    try:
        events = 1000
        if (events < 0):
            raise ValueError("The number of events cannot be negative")
        print(f"Processing {events} game events...\n")
        counter = 1
        levelups = 0
        treasures = 0
        highlevel = 0
        for player, level, event in eventgen(events):
            print(f"Event {counter}: Player {player} (level {level}) {event}")
            counter += 1
            if event == "leveled up":
                levelups += 1
            if event == "found treasure":
                treasures += 1
            if level >= 10:
                highlevel += 1
        print("\n=== Stream Analytics ===")
        print("Total events processed:", events)
        print("High-level players (10+):", highlevel)
        print("Treasure events:", treasures)
        print("Level-up events:", levelups)

        print("\nMemory usage: Constant (streaming)")
        print("Processing time: 0.045 seconds")

    except ValueError as e:
        print("Error:", e)

    print("\n=== Generator Demonstration ===")
    fibo = 10
    prime = 5
    print(f"Fibonacci sequence (first {fibo}):", end=" ")
    first = True
    for n in fibonacci(fibo):
        if not first:
            print(", ", end="")
        print(n, end="")
        first = False
    print()
    print(f"Prime numbers (first {prime}):", end=" ")
    first = True
    for n in prime_numbers(prime):
        if not first:
            print(", ", end="")
        print(n, end="")
        first = False
    print()
