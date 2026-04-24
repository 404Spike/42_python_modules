def test_watering_system() -> None:
    print("=== Garden Watering System ===\n")
    try:
        print("Testing normal watering...")
        water_plants(["tomato", "lettuce", "carrots"])
        print("\nTesting with error...")
        water_plants(["tomato", None, "carrots"])
    except ValueError as e:
        print(e)
    finally:
        print("\nCleanup always happens, even with errors!")


def water_plants(plant_list: list) -> None:
    print("Opening watering system")
    valid_plants = ["tomato", "lettuce", "carrots"]
    try:
        for plant in plant_list:
            if plant not in valid_plants:
                raise ValueError(
                    f"Error: Cannot water {plant} - invalid plant!"
                )
            else:
                print("Watering", plant)
        print("Watering completed successfully!")
    except ValueError as e:
        print(e)
    finally:
        print("Closing watering system (cleanup)")


if __name__ == "__main__":
    test_watering_system()
