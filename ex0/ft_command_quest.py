import sys


def main() -> None:
    print("=== Command Quest ===")
    args = sys.argv[1:]
    total_count = len(sys.argv)

    if total_count == 1:
        print("No arguments provided!")
        print(f"Program name: {sys.argv[0]}")
        print(f"Total arguments: {total_count}")
    else:
        print(f"Program name: {sys.argv[0]}")
        print(f"Arguments received: {total_count - 1}")

        count = 1
        for arg in args:
            print(f"Argument {count}: {arg}")
            count += 1

        print(f"Total arguments: {total_count}")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(e)
