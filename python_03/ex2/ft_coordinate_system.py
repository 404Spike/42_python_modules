import sys
import math


def ft_distance(default: tuple, position: tuple) -> float:
    x1, y1, z1 = default
    x2, y2, z2 = position
    distance = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2 + (z2 - z1) ** 2)
    return distance


def ft_parsing(coordinates: str) -> tuple:
    coordinates = coordinates.split(",")
    i = 0
    try:
        for value in coordinates:
            coordinates[i] = int(coordinates[i])
            i += 1
    except ValueError:
        raise
    if i != 3:
        raise ValueError(f"The number of coordinates must be 3, "
                         f"but {i} were passed")
    coordinates = tuple(coordinates)
    return coordinates


def ft_len(args: list) -> int:
    i = 0
    for arg in args:
        i += 1
    return i


if __name__ == "__main__":
    print("=== Game Coordinate System ===\n")
    default = (0, 0, 0)
    position = (10, 20, 5)
    print("Position created:", position)
    distance = ft_distance(default, position)
    print(
        f"Distance between {default} and {position} "
        f"is {ft_distance(default, position):.2f}\n"
    )
    argc = ft_len(sys.argv)
    if argc == 1 or sys.argv[1] == "":
        print("No arguments were given")
    elif argc > 2:
        print("Too many arguments")
    else:
        try:
            coordinates = ft_parsing(sys.argv[1])
            print(f'Parsing coordinates: "{sys.argv[1]}"')
            print(f"Parsed position: {coordinates}")
            print(
                f"Distance between {default} and {coordinates}: "
                f"{ft_distance(default, coordinates):.2f}\n"
            )
            print("Unpacking demonstration:")
            x, y, z = coordinates
            print(f"Player at x={x}, y={y}, z={z}")
            print(f"Coordinates: X={x}, Y={y}, Z={z}")
        except ValueError as e:
            msg, = e.args
            print(f'Parsing invalid coordinates: "{sys.argv[1]}"')
            print("Error parsing coordinates:", e)
            print(f'Error details - Type: ValueError, Args: ("{msg}",)')
