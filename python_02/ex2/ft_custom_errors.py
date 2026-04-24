class GardenError(Exception):
    def error_type_message(self) -> str:
        return "Caught a garden error:"


class PlantError(GardenError):
    def error_type_message(self) -> str:
        return "Caught PlantError:"


class WaterError(GardenError):
    def error_type_message(self) -> str:
        return "Caught WaterError:"


def garden_error(plant: str, stat: str, tank: str) -> None:
    print("\nTesting catching all garden errors...")
    try:
        if stat == "wilting":
            raise GardenError(f"The {plant} is wilting!")
    except GardenError as e:
        print(f"{e.error_type_message()} {e}")

    try:
        if tank == "empty":
            raise GardenError("Not enough water in the tank!")
    except GardenError as e:
        print(f"{e.error_type_message()} {e}")


def plant_error(plant: str, stat: str) -> None:
    print("\nTesting PlantError...")
    try:
        if stat == "wilting":
            raise PlantError(f"The {plant} is wilting!")
    except PlantError as e:
        print(f"{e.error_type_message()} {e}")


def water_error(tank: str) -> None:
    print("\nTesting WaterError...")
    try:
        if tank == "empty":
            raise WaterError("Not enough water in the tank!")
    except WaterError as e:
        print(f"{e.error_type_message()} {e}")


if __name__ == "__main__":
    print("=== Custom Garden Errors Demo ===")

    plant = "tomato"
    stat = "wilting"
    tank = "empty"

    plant_error(plant, stat)
    water_error(tank)
    garden_error(plant, stat, tank)

    print("\nAll custom error types work correctly!")
