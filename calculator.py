from data import CRITTERS, PLANTS, GEYSERS

def geyser_average_per_cycle(rate_kg_per_cycle, iteration_percent, year_percent):
    return rate_kg_per_cycle * iteration_percent * year_percent

def calculate_coal_production(critter_type, count):
    key = critter_type.lower().strip().replace(" ", "_")

    if key not in CRITTERS:
        raise ValueError(f"Unknown critter: {critter_type}")

    critter = CRITTERS[key]

    total_per_cycle = critter["excrement_per_cycle"] * count
    total_food_consumed = critter["consumed_per_cycle"] * count

    return {
        "critter": critter["display_name"],
        "count": count,
        "total_coal_kg_per_cycle": total_per_cycle,
        "total_food_kg_per_cycle": total_food_consumed,
    }

def plants_needed(critter, plant_key, count, is_domestic=True):
    mode = "domestic" if is_domestic else "wild"

    eaten_per_cycle = critter["diet_options"][plant_key]
    growth_cycles = PLANTS[plant_key]["growth_cycles"][mode]

    regrowth_per_cycle = 1 / growth_cycles

    return eaten_per_cycle / regrowth_per_cycle * count

if __name__ == "__main__":
    drecko = CRITTERS["drecko"]

    needed = plants_needed(drecko, "mealwood", 8, is_domestic=True)
    print(f"8 Dreckos on domestic Mealwood need {needed} plants")

    needed_wild = plants_needed(drecko, "mealwood", 8, is_domestic=False)
    print(f"8 Dreckos on wild Mealwood need {needed_wild} plants")

    hatch_type = input("Enter hatch type: ")
    critter_total = int(input("Enter number of critters: "))

    result = calculate_coal_production(hatch_type, critter_total)
    print(result)

