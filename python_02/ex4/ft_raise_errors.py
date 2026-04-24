def test_plant_checks() -> None:
    print("=== Garden Plant Health Checker ===\n")
    print("Testing good values...")
    try:
        print(check_plant_health("tomato", 3, 6))
    except ValueError as e:
        print(e)
    print("Testing empty plant name...")
    try:
        print(check_plant_health("", 5, 6))
    except ValueError as e:
        print(e)
    print("Testing bad water level...")
    try:
        print(check_plant_health("tomato", 15, 6))
    except ValueError as e:
        print(e)
    print("Testing bad sunlight hours...")
    try:
        print(check_plant_health("tomato", 5, 0))
    except ValueError as e:
        print(e)
    print("All error raising tests completed!")


def check_plant_health(
        plant_name: str,
        water_level: int,
        sunlight_hours: int
) -> str:
    try:
        water_level = int(water_level)
        sunlight_hours = int(sunlight_hours)
    except ValueError as e:
        raise ValueError(f"Error: {e}\n")
    if plant_name == "" or plant_name is None:
        raise ValueError("Error: Plant name cannot be empty!\n")
    if water_level > 10:
        raise ValueError(
            f"Error: Water level {water_level} is too high (max 10)\n")
    elif water_level < 1:
        raise ValueError(
            f"Error: Water level {water_level} is too low (min 1)\n")
    if sunlight_hours < 2:
        raise ValueError(
            f"Error: Sunlight hours {sunlight_hours} is too low (min 2)\n")
    elif sunlight_hours > 12:
        raise ValueError(
            f"Error: Sunlight hours {sunlight_hours} is too high (max 12)\n"
        )

    return f"Plant '{plant_name}' is healthy!\n"


if __name__ == "__main__":
    test_plant_checks()
