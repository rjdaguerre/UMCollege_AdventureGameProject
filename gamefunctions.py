#Raynee Daguerre
#CS150
#Assignment 5: Game Functions
#22FEB2026

import random


def purchase_item(itemPrice, startingMoney, quantityToPurchase=1):

    max_affordable = startingMoney // itemPrice
    num_purchased = min(quantityToPurchase, max_affordable)
    leftover_money = startingMoney - (num_purchased * itemPrice)
    return num_purchased, leftover_money


def new_random_monster():
    
    monster_stats = [
        {
            "name": "Goblin",
            "description": ("This is a lone goblin. When it notices you, "
                            "it rushes at you quickly with a sharp dagger drawn."),
            "health_range": (8, 20),
            "power_range": (3, 8),
            "money_range": (5, 30),
        },
        {
            "name": "Vulture",
            "description": ("You discover a vulture eating the remains of two orcs "
                            "that appear to have killed each other. They were "
                            "carrying a chest that contains a small treasure horde. "
                            "You will need to scare off the vulture before you can "
                            "take the treasure."),
            "health_range": (1, 5),
            "power_range": (1, 4),
            "money_range": (200, 600),
        },
        {
            "name": "Troll",
            "description": ("A massive troll blocks the narrow bridge ahead. "
                "It scratches its warty head and raises a club the size of a tree trunk."),
            "health_range": (40, 80),
            "power_range": (12, 22),
            "money_range": (50, 150),
        },

        {
            "name": "Skeleton Archer",
            "description": ("The clatter of bones announces its presence before you see it. "
                "A skeleton archer nocks a flaming arrow and takes aim from atop a crumbling wall."),
            "health_range": (15, 30),
            "power_range": (8, 16),
            "money_range": (20, 80),
        },
    ]

    statblock = random.choice(monster_stats)
    monster = {
        "name": statblock["name"],
        "description": statblock["description"],
        "health": random.randint(statblock["health_range"][0],
                                 statblock["health_range"][1]),
        "power": random.randint(statblock["power_range"][0],
                                statblock["power_range"][1]),
        "money": random.randint(statblock["money_range"][0],
                                statblock["money_range"][1]),
    }
    return monster

# Test purchase_item
print(purchase_item(123, 1000, 3))
print(purchase_item(123, 201, 3))
print(purchase_item(341, 2112)) 

# Test new_random_monster
print(new_random_monster())
print(new_random_monster())
print(new_random_monster())
