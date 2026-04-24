def garden_operations() -> None:
    print("Testing ValueError...")
    int("abc")

    print("Testing ZeroDivisionError...")
    10 / 0

    print("Testing FileNotFoundError...")
    f = open("missing.txt", "r")
    f.close()

    print("Testing KeyError...")
    plants = {"rose": 5}
    plants["missing_plant"]


def test_error_types() -> None:
    print("=== Garden Error Types Demo ===\n")

    try:
        print("Testing ValueError...")
        int("abc")
    except ValueError:
        print("Caught ValueError: invalid literal for int()\n")

    try:
        print("Testing ZeroDivisionError...")
        10 / 0
    except ZeroDivisionError:
        print("Caught ZeroDivisionError: division by zero\n")

    try:
        print("Testing FileNotFoundError...")
        f = open("missing.txt", "r")
        f.close()
    except FileNotFoundError:
        print("Caught FileNotFoundError: No such file 'missing.txt'\n")

    try:
        print("Testing KeyError...")
        plants = {"rose": 5}
        plants["missing_plant"]
    except KeyError:
        print("Caught KeyError: 'missing_plant\n")

    print("Testing multiple errors together...")
    try:
        int("abc")
        10 / 0
        f = open("missing.txt", "r")
        f.close()
        plants = {"rose": 5}
        plants["missing_plant"]
    except (ValueError, ZeroDivisionError, FileNotFoundError, KeyError):
        print("Caught an error, but program continues!\n")

    print("All error types tested successfully!")


if __name__ == "__main__":
    test_error_types()
