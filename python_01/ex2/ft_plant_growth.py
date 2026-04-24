#!/usr/bin/env python3

class Plant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self.height = height
        self.day = age

    def grow(self) -> None:
        self.height += 1

    def age(self) -> None:
        self.day += 1

    def get_info(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.day} days old")


if __name__ == "__main__":
    print("=== Day 1 ===")
    rose = Plant("Rose", 25, 30)
    sunflower = Plant("Sunflower", 80, 45)
    cactus = Plant("Cactus", 15, 120)

    plants = [rose, sunflower, cactus]
    for plant in plants:
        plant.get_info()

    for i in range(1, 7):
        for plant in plants:
            plant.grow()
            plant.age()
    print("=== Day 7 ===")

    for plant in plants:
        plant.get_info()
    print(f"Growth this week: +{i}cm")
