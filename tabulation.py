from random import randint

from tables.tsat1_keywords import tsat1_keywords
from tables.tsat2_keywords import tsat2_keywords

def roll_tsat1_keywords(num):
    words = tsat1_keywords[randint(0,len(tsat1_keywords)-1)]
    if num > 1:
        for i in range(1,num):
            words = words + ", " + tsat1_keywords[randint(0,len(tsat1_keywords)-1)]
    return words

def roll_tsat2_keywords(num):
    words = tsat2_keywords[randint(0,len(tsat2_keywords)-1)]
    if num > 1:
        for i in range(1,num):
            words = words + ", " + tsat2_keywords[randint(0,len(tsat2_keywords)-1)]
    return words
