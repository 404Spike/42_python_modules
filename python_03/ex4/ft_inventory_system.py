import sys


def ft_nestdict(dictionary: dict) -> dict:
    scarce = {}
    moderate = {}
    abundant = {}

    for key, value in dictionary.items():
        if value < 4:
            scarce[key] = value
        elif value >= 4 and value < 10:
            moderate[key] = value
        else:
            abundant[key] = value
    new = {"Abundant": abundant, "Moderate": moderate, "Scarce": scarce}
    return new


def ft_getdict(args: list) -> dict:
    dictionary = {}
    try:
        for arg in args:
            key, val = arg.split(":")
            if int(val) < 0:
                raise ValueError
            if key in dictionary:
                dictionary[key] += int(val)
            else:
                dictionary[key] = int(val)
    except ValueError:
        raise ValueError(f"Missing or invalid quantity after ':' in '{arg}'")
    return dictionary


def ft_plural(n: int) -> str:
    if (n == 1):
        return "unit"
    else:
        return "units"


if __name__ == "__main__":
    argc = len(sys.argv)
    try:
        if argc == 1:
            raise ValueError("No arguments given")
        for arg in sys.argv[1:]:
            count = 0
            for character in arg:
                if character == ":":
                    count += 1
            if count != 1:
                raise ValueError(
                    f"Argument '{arg}' is not valid - "
                    f"Expected format: 'Item:Quantity'"
                )
        inventory = ft_getdict(sys.argv[1:])
        print("=== Inventory System Analysis ===")
        total_values = 0
        total_keys = 0
        for item in inventory:
            total_values += inventory.get(item)
            total_keys += 1
        if total_values == 0:
            raise ValueError("There are 0 items in your inventory")
        print("Total items in inventory:", total_values)
        print("Unique item types:", total_keys)

        print("\n=== Current Inventory ===")
        for key in inventory:
            name = key
            quantity = inventory.get(key)
            gram = ft_plural(quantity)
            percent = (quantity / total_values) * 100
            print(f"{name}: {quantity} {gram} ({percent:.1f}%)")

        print("\n=== Inventory Statistics ===")
        most = 0
        for key in inventory:
            current = inventory.get(key)
            if current > most:
                most = current
        gram = ft_plural(most)
        for key, value in inventory.items():
            if value == most:
                name = key
        print(f"Most abundant: {name} ({most} {gram})")
        least = most
        for key in inventory:
            current = inventory.get(key)
            if current < least:
                least = current
        gram = ft_plural(least)
        for key, value in inventory.items():
            if value == least:
                name = key
        print(f"Least abundant: {name} ({least} {gram})")

        print("\n=== Item Categories ===")
        nested = ft_nestdict(inventory)
        for category, items in nested.items():
            if len(items) != 0:
                print(f"{category}: {items}")

        print("\n=== Management Suggestions ===")
        suggestions = {}
        for key, value in inventory.items():
            if value < 2:
                suggestions[key] = value
        if len(suggestions) != 0:
            print("Restock needed:", end=" ")
            first = True
            for key in suggestions:
                if not first:
                    print(", ", end="")
                print(key, end="")
                first = False
            print()
        else:
            print("No restock needed")

        print("\n=== Dictionary Properties Demo ===")
        print("Dictionary keys:", end=" ")
        first = True
        for key in inventory.keys():
            if not first:
                print(", ", end="")
            print(key, end="")
            first = False
        print()
        print("Dictionary values:", end=" ")
        first = True
        for value in inventory.values():
            if not first:
                print(", ", end="")
            print(value, end="")
            first = False
        print()
        key = "sword"
        bl = key in inventory
        print(f"Sample lookup - {key} in inventory: {bl}")
    except ValueError as e:
        print("Error:", e)
