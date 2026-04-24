from ex0 import FlameFactory, AquaFactory, CreatureFactory


def testing_factory(factory: CreatureFactory) -> None:
    print("Testing factory")
    try:
        if not isinstance(factory, CreatureFactory):
            raise Exception("Can't create the base and evolved Creature")
        else:
            base = factory.create_base()
            evolved = factory.create_evolved()
            print(base.describe())
            print(base.attack())
            print(evolved.describe())
            print(evolved.attack())
            print()
    except Exception as e:
        print(e)


def testing_battle(flame: CreatureFactory, aqua: CreatureFactory) -> None:
    print("Testing battle")
    try:
        if not isinstance(flame, CreatureFactory) or not isinstance(
            aqua, CreatureFactory
        ):
            raise Exception("Can't create the base and evolved Creature")
        else:
            flame_base = flame.create_base()
            aqua_base = aqua.create_base()
            print(flame_base.describe())
            print(" vs.")
            print(aqua_base.describe())
            print(" fight!")
            print(flame_base.attack())
            print(aqua_base.attack())
    except Exception as e:
        print(e)


def main() -> None:
    try:
        flame_factory = FlameFactory()
        aqua_factory = AquaFactory()
        testing_factory(flame_factory)
        testing_factory(aqua_factory)
        testing_battle(flame_factory, aqua_factory)
    except Exception as e:
        print(e)


if __name__ == "__main__":
    main()
