CRITTERS = {
    "hatch": {
        "display_name": "Hatch",
        "diet_type": "mass",
        "consumed_per_cycle": 140.0,
        "unit": "kg",
        "diet_options": [
            "sedimentary_rock",
            "dirt",
            "sandstone",
            "crushed_rock",
            "shale",
            "clay",
            "sand",
            "silt_stone",
            "coquina",
        ],
        "excrement_type": "coal",
        "excrement_per_cycle": 70.0,
    },
    "stone_hatch": {
        "display_name": "Stone Hatch",
        "diet_type": "mass",
        "consumed_per_cycle": 140.0,
        "unit": "kg",
        "diet_options": [
            "igneous_rock",
            "granite",
            "obsidian",
            "sedimentary_rock",
            "basalt",
        ],
        "excrement_type": "coal",
        "excrement_per_cycle": 70.0,
    },
    "smooth_hatch": {
        "display_name": "Smooth Hatch",
        "diet_type": "mass",
        "consumed_per_cycle": 100.0,
        "unit": "kg",
        "diet_options": ["metal_ore"],
        "excrement_type": "refined_metal",
        "excrement_per_cycle": 75.0,
    },
    "sage_hatch": {
        "display_name": "Sage Hatch",
        "diet_type": "mass",
        "consumed_per_cycle": 140.0,
        "unit": "kg",
        "diet_options": [
            "dirt",
            "slime",
            "algae",
            "fertalizer",
            "polluted_dirt",
            "polluted_mud",
            "corallium",                         
            ],
        "excrement_type": "coal",
        "excrement_per_cycle": 140.0,
    },
    "drecko": {
        "display_name": "Drecko",
        "diet_type": "plants",
        "unit": "plants",
        "diet_options": {
            "mealwood": 0.25,
            "balm_lily": 0.06,
            "pincha_pepper": 0.09,
        },
        "excrement_type": "phosphorite",
        "excrement_per_cycle": 10.0,
    }
}

PLANTS = {
    "mealwood": {
        "display_name": "Mealwood",
        "growth_cycles": {
            "domestic": 3.0,
            "wild": 12.0,
        },
    },
    "balm_lily": {
        "display_name": "Balm Lily",
        "growth_cycles": {
            "domestic": 12.0,
            "wild": 48.0,
        },
    },
    "pincha_pepperplant": {
        "display_name": "Pincha Pepperplant",
        "growth_cycles": {
            "domestic": 8.0,
            "wild": 32.0,
        },
    },
}

GEYSERS = {
    #geyser
}