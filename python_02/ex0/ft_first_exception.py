def test_temperature_input() -> None:
    print("=== Garden Temperature Checker ===\n")
    args = ["25", "abc", "100", "-50"]
    for arg in args:
        print(f"Testing temperature: {arg}")
        try:
            check_temperature(arg)
        except (ValueError) as e:
            print(e)
    print("All tests completed - program didn't crash!")


def check_temperature(temp_str: str) -> int:
    try:
        temp_str = int(temp_str)
    except (ValueError, TypeError):
        raise ValueError(f"Error: '{temp_str}' is not a valid number\n")
    if temp_str < 0:
        raise ValueError(
            f"Error: {temp_str}°C is too cold for plants (min 0°C)\n")
    elif temp_str > 40:
        raise ValueError(
            f"Error: {temp_str}°C is too hot for plants (max 40°C)\n")
    else:
        print(f"Temperature {temp_str}°C is perfect for plants!\n")
        return temp_str


if __name__ == "__main__":
    test_temperature_input()
