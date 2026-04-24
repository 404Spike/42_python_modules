from ex1 import HealingCreatureFactory, TransformCreatureFactory


def healing_factory(healer: HealingCreatureFactory) -> None:
    try:
        if not isinstance(healer, HealingCreatureFactory):
            raise Exception("Can't create the base and evolved Creature")
        else:
            print("Testing Creature with healing capability")
            print(" base:")
            sproutling = healer.create_base()
            print(sproutling.describe())
            print(sproutling.attack())
            print(sproutling.heal())

            print(" evolved:")
            bloomelle = healer.create_evolved()
            print(bloomelle.describe())
            print(bloomelle.attack())
            print(bloomelle.heal())
            print()
    except Exception as e:
        print(e)


def transforming_factory(transformer: TransformCreatureFactory) -> None:
    try:
        if not isinstance(transformer, TransformCreatureFactory):
            raise Exception("Can't create the base and evolved Creature")
        else:
            print("Testing Creature with transform capability")
            print(" base:")
            shiftling = transformer.create_base()
            print(shiftling.describe())
            print(shiftling.attack())
            print(shiftling.transform())
            print(shiftling.attack())
            print(shiftling.revert())

            print(" evolved:")
            morphagon = transformer.create_evolved()
            print(morphagon.describe())
            print(morphagon.attack())
            print(morphagon.transform())
            print(morphagon.attack())
            print(morphagon.revert())
    except Exception as e:
        print(e)


def main() -> None:
    try:
        heal = HealingCreatureFactory()
        healing_factory(heal)
        transformer = TransformCreatureFactory()
        transforming_factory(transformer)
    except Exception as e:
        print(e)


if __name__ == "__main__":
    main()
