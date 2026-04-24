#!/usr/bin/env python3

class Plant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self.hgt = height
        self.day = age

    def get_info(self) -> None:
        print(f"Created: {self.name} ({self.hgt}cm, {self.day} days)")


if __name__ == "__main__":
    print("=== Plant Factory Output ===")
    rose = Plant("Rose", 25, 30)
    oak = Plant("Oak", 200, 365)
    cactus = Plant("Cactus", 5, 90)
    sunflower = Plant("Sunflower", 80, 45)
    fern = Plant("Fern", 15, 120)

    plants = [rose, oak, cactus, sunflower, fern]
    i = 0
    for plant in plants:
        plant.get_info()
        i += 1
    print(f"\nTotal plants created: {i}")
