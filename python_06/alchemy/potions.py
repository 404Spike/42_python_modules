from elements import create_fire, create_water
from .elements import create_air, create_earth


def healing_potion() -> str:
    msg = f"Healing potion brewed with '{create_earth()}' and '{create_air()}'"
    return msg


def strength_potion() -> str:
    msg = (f"Strength potion brewed with "
           f"'{create_fire()}' and '{create_water()}'")
    return msg
