import alchemy.elements


def main() -> None:
    print("=== Alembic 2 ===")
    print("Using: 'from ... import ...' structure to access elements.py")
    print("Testing create_water:", alchemy.elements.create_earth())


if __name__ == "__main__":
    main()
