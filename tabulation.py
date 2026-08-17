from numpy.random import choice
from random import randint, getrandbits

from constants import Rarity
import tables.magic_items
import tables.misc
import tables.taverns as taverns
from tables.tsat1_keywords import tsat1_keywords
from tables.tsat2_keywords import tsat2_keywords

def roll_tsat1_keywords(num):
    words = tsat1_keywords[randint(0,len(tsat1_keywords)-1)]
    if num > 1:
        for _ in range(1,num):
            words = words + ", " + tsat1_keywords[randint(0,len(tsat1_keywords)-1)]
    return words

def roll_tsat2_keywords(num):
    words = tsat2_keywords[randint(0,len(tsat2_keywords)-1)]
    if num > 1:
        for _ in range(1,num):
            words = words + ", " + tsat2_keywords[randint(0,len(tsat2_keywords)-1)]
    return words

def roll_combined_keywords(num):
    words = roll_combined_keyword()
    if num > 1:
        for _ in range(1,num):
            words = words + ", " + roll_combined_keyword()
    return words

def roll_combined_keyword():
    which_list = getrandbits(1)
    if which_list:
        return tsat1_keywords[randint(0,len(tsat1_keywords)-1)]
    return tsat2_keywords[randint(0,len(tsat2_keywords)-1)]

def roll_tavern():
    qualities = [x['quality'] for x in taverns.tavern_quality]
    qualities_weights = [x['weight'] for x in taverns.tavern_quality]
    rumors = [x['amount'] for x in taverns.tavern_rumors]
    rumors_weights = [x['weight'] for x in taverns.tavern_rumors]
    attitudes = [x['service'] for x in taverns.tavern_attitudes]
    attitudes_weights = [x['weight'] for x in taverns.tavern_attitudes]

    num_rooms = taverns.num_rooms[randint(0,len(taverns.num_rooms)-1)]
    name_a = taverns.tavern_name_a[randint(0,len(taverns.tavern_name_a)-1)]
    name_b = taverns.tavern_name_b[randint(0,len(taverns.tavern_name_b)-1)]
    quality = choice(qualities, p=qualities_weights)
    num_rumors = choice(rumors, p=rumors_weights)
    attitude = choice(attitudes, p=attitudes_weights)
    
    return f"**{name_a} {name_b}:** {'an' if quality[0].lower() in 'aeiou' else 'a'} {quality} quality tavern that offers {attitude} service, with {num_rooms} {'room' if num_rooms == 1 else 'rooms'} and {num_rumors} {'rumor' if num_rumors == 1 else 'rumors'}"

def roll_rumors(num=1):
    if num == 1:
        return roll_rumor()
    rumors = ""
    for _ in range(0,num):
        rumors += "- " + roll_rumor() + "\n"
    return rumors

def roll_rumor():
    subjects = ["person", "creature", "place", "thing"]
    subject = subjects[randint(0,len(subjects)-1)]

    # if subject == "person":


def roll_magic_item(rarity=None):
    if not rarity:
        weights = [x["weight"] for x in tables.magic_items.rarity_weights]
        rarity = choice(tables.magic_items.rarity_weights, p=weights)["rarity"]

    if rarity == Rarity.COMMON:
        return tables.magic_items.common_items[randint(0,len(tables.magic_items.common_items)-1)]
    elif rarity == Rarity.UNCOMMON:
        return tables.magic_items.uncommon_items[randint(0,len(tables.magic_items.uncommon_items)-1)]
    elif rarity == Rarity.RARE:
        return tables.magic_items.rare_items[randint(0,len(tables.magic_items.rare_items)-1)]
    return tables.magic_items.very_rare_items[randint(0,len(tables.magic_items.very_rare_items)-1)]
    

def roll_artifact():
    return "artifact placeholder"

def roll_npc():
    return "npc placeholder"