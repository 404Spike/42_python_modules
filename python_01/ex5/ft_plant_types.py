#!/usr/bin/env python3

class Plant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age


class Flower(Plant):
    def __init__(self, name: str, height: int, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self.color = color

    def bloom(self) -> None:
        print(f"{self.name} is blooming beautifully!")

    def get_status(self) -> None:
        print(
            f"{self.name} (Flower): {self.height}cm, "
            f"{self.age} days, {self.color} color"
        )
        self.bloom()


class Tree(Plant):
    def __init__(self, name: str, height: int, age: int, trunk_diameter: int
                 ) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        print(f"{self.name} provides 78 square meters of shade")

    def get_status(self) -> None:
        print(
            f"{self.name} (Tree): {self.height}cm, "
            f"{self.age} days, {self.trunk_diameter}cm diameter"
        )
        self.produce_shade()


class Vegetable(Plant):
    def __init__(
        self,
        name: str,
        height: int,
        age: int,
        nutritional_value: str,
        harvest_season: str,
    ) -> None:
        super().__init__(name, height, age)
        self.nutritional_value = nutritional_value
        self.harvest_season = harvest_season

    def get_status(self) -> None:
        print(
            f"{self.name} (Vegetable): {self.height}cm, {self.age} days, "
            f"{self.harvest_season} harvest"
        )
        print(f"{self.name} is {self.nutritional_value}")


if __name__ == "__main__":
    print("=== Garden Plant Types ===")

    rose = Flower("Rose", 25, 30, "red")
    tulip = Flower("Tulip", 20, 15, "yellow")
    maple = Tree("Maple", 300, 1200, 35)
    oak = Tree("Oak", 500, 1825, 50)
    lettuce = Vegetable("Lettuce", 15, 40, "low in calories", "spring")
    tomato = Vegetable("Tomato", 80, 90, "rich in vitamin C", "summer")

    plants = [rose, tulip, maple, oak, lettuce, tomato]

    for plant in plants:
        print("")
        plant.get_status()
