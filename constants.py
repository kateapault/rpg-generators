from enum import StrEnum

class Difficulty(StrEnum):
    EASY = "easy"
    MEDIUM = "medium"
    HARD = "hard"
    DEADLY = "deadly"

class Rarity(StrEnum):
    COMMON = "common"
    UNCOMMON = "uncommon"
    RARE = "rare"
    VERY_RARE = "very_rare"
    LEGENDARY = "legendary"

class RollOn(StrEnum):
    ABILITY = "ability"
    SKILL = "skill"
    DAMAGE_TYPE = "damage_type"
    SPELL_CANTRIP = "cantrip"
    SPELL_LVL_1 = "level_1_spell"
    SPELL_LVL_2 = "level_2_spell"
    SPELL_LVL_3 = "level_3_spell"
    SPELL_LVL_4 = "level_4_spell"
    SPELL_LVL_5 = "level_5_spell"
    SPELL_LVL_6 = "level_6_spell"
    SPELL_LVL_7 = "level_7_spell"
    SPELL_LVL_8 = "level_8_spell"
    SPELL_LVL_9 = "level_9_spell"
    
class Classes(StrEnum):
    ARTIFICER = "Artificer"
    BARBARIAN = "Barbarian"
    BARD = "Bard"
    CLERIC = "Cleric"
    DRUID = "Druid"
    FIGHTER = "Fighter"
    MONK = "Monk"
    PALADIN = "Paladin"
    RANGER = "Ranger"
    ROGUE = "Rogue"
    SORCERER = "Sorcerer"
    WARLOCK = "Warlock"
    WIZARD = "Wizard"