def validate_ingredients(ingredients: str):
    from .light_spellbook import light_spell_allowed_ingredients

    allowed = light_spell_allowed_ingredients()
    lower = ingredients.lower()
    for ingredient in allowed:
        if ingredient in lower:
            return f"{ingredients} - VALID"
    return f"{ingredients} - INVALID"
