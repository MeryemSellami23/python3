import math


def create_position(x: int, y: int, z: int) -> tuple:
    return (tuple([x, y, z]))


def calculate_distance(pos1: tuple, pos2: tuple) -> float:
    x1, y1, z1 = pos1
    x2, y2, z2 = pos2
    return math.sqrt((x2 - x1)**2 + (y2 - y1)**2 + (z2 - z1)**2)


def parse_coordinates(coord_string: str) -> tuple | None:
    try:
        parts = coord_string.split(",")

        if len(parts) != 3:
            print("Error: coordinates must contain exactly 3 values (x,y,z)")
            return None
        x = int(parts[0])
        y = int(parts[1])
        z = int(parts[2])
        print(f"\nParsing coordinates: \"{coord_string}\"")
        print(f"Parsed position:{(x, y, z)}")
        dist1 = calculate_distance((0, 0, 0), (x, y, z))
        print(f"Distance between {0, 0, 0} and {(x, y, z)}: {dist1}")

        return (x, y, z)

    except ValueError as e:
        message, = e.args
        print(f"\nParsing invalid coordinates: \"{coord_string}\"")
        print(f"Error parsing coordinates: {e}")
        print(f"Error details - Type: ValueError, Args: "
              f'("{message}",)')
        return None


def unpaking(parsing: tuple) -> None:
    print("\nUnpacking demonstration:")
    x, y, z = parsing
    print(f"Player at x={x}, y={y}, z={z}")
    print(f"Coordinates: X={x}, Y={y}, Z={z}")


def main() -> None:
    print("=== Game Coordinate System ===\n")
    position = create_position(10, 20, 5)
    print(f"Position created:{position}")

    try:
        origin = (0, 0, 0)
        dist = calculate_distance(origin, position)
        print(f"Distance between {origin} and {position}: {dist:.2f}")
    except Exception as e:
        print(e)

    try:
        valid_input = "3,4,0"
        parsing = parse_coordinates(valid_input)
    except Exception as e:
        print(e)

    try:
        invalid_input = "abc,def,ghi"
        parse_coordinates(invalid_input)
    except Exception as e:
        print(e)

    if parsing is not None:
        unpaking(parsing)


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(e)
