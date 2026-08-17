from random import randint

from constants import Difficulty
from tables.combat_crs import single_pc_crs, duo_pc_crs
import tables.enemy_lists

enemy_lists = {
    "undead": tables.enemy_lists.undead,
    "coastal": tables.enemy_lists.coastal,
}


def generate_difficulty():
    roll = randint(1,6)
    if roll == 6:
        return Difficulty.DEADLY
    elif roll > 3:
        return Difficulty.HARD
    elif roll > 1:
        return Difficulty.MEDIUM
    return Difficulty.EASY

def select_config(player_level, difficulty, two_pcs=False):
    cr_list = duo_pc_crs if two_pcs else single_pc_crs
    if player_level > len(cr_list):
        print("ERROR: out of range")
    cr_options = cr_list[player_level+1][difficulty]

    return cr_options[randint(0,len(cr_options)-1)]


# TODO repick combo if no CR available on list
def build_encounter(player_level, difficulty, enemy_set="undead", two_pcs=False):
    config = select_config(player_level, difficulty, two_pcs=two_pcs)
    combat = ""
    for element in config:
        enemy_options = enemy_lists[enemy_set][element['CR']]
        enemy = enemy_options[0]
        if len(enemy_options) > 1:
            enemy = enemy_options[randint(0,len(enemy_options)-1)]
        combat += f"{element['Num']} {enemy} & "

    return combat[:-3]