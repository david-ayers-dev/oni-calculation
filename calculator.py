from data import CRITTERS

def calculate_coal_production(critter_type, count):
    key = critter_type.lower().strip()

    if key not in CRITTERS:
        raise ValueError(f"Unknown critter: {critter_type}")

    critter = CRITTERS[key]

    total_per_cycle = critter["production_per_cycle"] * count
    total_food_consumed = critter["consumed_per_cycle"] * count

    return {
        "critter": critter["display_name"],
        "count": count,
        "total_coal_kg_per_cycle": total_per_cycle,
        "total_food_kg_per_cycle": total_food_consumed,
    }

if __name__ == "__main__":
    result = calculate_coal_production("hAtch", 8)
    print(result)
