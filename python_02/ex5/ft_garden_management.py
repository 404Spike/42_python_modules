class GardenManager(Exception):
    def add_plant(plant_list: list, plant_name: str) -> list:
        try:
            if plant_name == "" or plant_name is None:
                raise ValueError(
                    "Error adding plant: Plant name cannot be empty!"
                )
            else:
                plant_list += [plant_name]
                print(f"Added {plant_name} successfully")
        except ValueError as e:
            print(e)

    def water_plants(valid_list: list, plant_list: list) -> None:
        print("Opening watering system")
        try:
            for plant in plant_list:
                if plant not in valid_list:
                    raise ValueError(
                        f"Error: Cannot water {plant} - invalid plant!"
                    )
                else:
                    print(f"Watering {plant} - success")
        except ValueError as e:
            print(e)
        finally:
            print("Closing watering system (cleanup)")

    def check_plant_health(
        plant_name: str, water_level: int, sunlight_hours: int
    ) -> str:
        try:
            water_level = int(water_level)
            sunlight_hours = int(sunlight_hours)
        except ValueError as e:
            raise ValueError(f"Error: {e}")
        try:
            if plant_name == "":
                raise ValueError("Error: Plant name cannot be empty!\n")
            if water_level > 10:
                raise ValueError(
                    f"Error checking {plant_name}: "
                    f"Water level {water_level} is too high (max 10)"
                )
            elif water_level < 1:
                raise ValueError(
                    f"Error checking {plant_name}: "
                    f"Water level {water_level} is too low (min 1)"
                )
            if sunlight_hours < 2:
                raise ValueError(
                    f"Error checking {plant_name}: "
                    f"Sunlight hours {sunlight_hours} is too low (min 2)"
                )
            elif sunlight_hours > 12:
                raise ValueError(
                    f"Error checking {plant_name}: "
                    f"Sunlight hours {sunlight_hours} is too high (max 12)"
                )
        except ValueError as e:
            return e
        plant = plant_name
        water = water_level
        sun = sunlight_hours
        return f"{plant}: healthy  (water: {water}, sun: {sun})"


def test_garden_management() -> None:
    print("=== Garden Management System ===\n")
    plant_list = []
    print("Adding plants to garden...")
    GardenManager.add_plant(plant_list, "tomato")
    GardenManager.add_plant(plant_list, "lettuce")
    GardenManager.add_plant(plant_list, "")
    print("\nWatering plants...")
    GardenManager.water_plants(plant_list, plant_list)
    print("\nChecking plant health...")
    print(GardenManager.check_plant_health("tomato", 5, 8))
    print(GardenManager.check_plant_health("lettuce", 15, 8))

    def error_recovery(water: str) -> None:
        print("\nTesting error recovery...")
        try:
            if water == "empty":
                raise ValueError(
                    "Caught GardenError: Not enough water in tank"
                )
        except ValueError as e:
            print(e)
            print("System recovered and continuing...")
    error_recovery("empty")
    print("\nGarden management system test complete!")


if __name__ == "__main__":
    test_garden_management()
