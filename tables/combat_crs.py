from constants import Difficulty

level1 = {
    Difficulty.EASY: [
        [{"CR": "0", "Num": 1}],
        [{"CR": "0", "Num": 2}]
    ],
    Difficulty.MEDIUM: [
        [{"CR": "1/8", "Num": 1}],
        [{"CR": "0", "Num": 2}]
    ],
    Difficulty.HARD: [
        [{"CR": "1/8", "Num": 1}, {"CR": "0", "Num": 1}],
        [{"CR": "1/4", "Num": 1}],
        [{"CR": "0", "Num": 0}]
    ],
    Difficulty.DEADLY: [
        [{"CR": "1/8", "Num": 2}],
        [{"CR": "0", "Num": 4}],
        [{"CR": "1/4", "Num": 1},{"CR": "0", "Num": 1}]
    ],
}

level2 = {
    Difficulty.EASY: [
        [{"CR": "1/8", "Num": 1}],
        [{"CR": 0, "Num": 2}]
    ],
    Difficulty.MEDIUM: [
        [{"CR": "1/8", "Num": 2}],
        [{"CR": "0", "Num": 4}],
        [{"CR": "1/4", "Num": 1}, {"CR": "0", "Num": 1}]
    ],
    Difficulty.HARD: [
        [{"CR": "1/2", "Num": 1}],
        [{"CR": "1/4", "Num": 1}, {"CR": "1/8", "Num": 1}],
        [{"CR": "1/8", "Num": 2}, {"CR": "0", "Num": 1}]
    ],
    Difficulty.DEADLY: [
        [{"CR": "1/8", "Num": 3}],
        [{"CR": "1/4", "Num": 2}],
        [{"CR": "1/4", "Num": 1}, {"CR": "0", "Num": 3}],
        [{"CR": "1/8", "Num": 3}, {"CR": "0", "Num": 1}]
    ],
}

level3 = {
    Difficulty.EASY: [
        [{"CR": "1/8", "Num": 1}, {"CR": "0", "Num": 1}],
        [{"CR": "1/4", "Num": 1}],
        [{"CR": "0", "Num": 3}]
    ],
    Difficulty.MEDIUM: [
        [{"CR": "1/2", "Num": 1}],
        [{"CR": "1/4", "Num": 1}, {"CR": "1/8", "Num": 1}],
        [{"CR": "1/8", "Num": 2}, {"CR": "0", "Num": 1}]
    ],
    Difficulty.HARD: [
        [{"CR": "1/4", "Num": 1}, {"CR": "0", "Num": 4}],
        [{"CR": "1/8", "Num": 3}, {"CR": "0", "Num": 2}],
        [{"CR": "1/8", "Num": 2}, {"CR": "1/4", "Num": 1}],
        [{"CR": "1", "Num": 1}]
    ],
    Difficulty.DEADLY: [
        [{"CR": "1/2", "Num": 1}, {"CR": "1/8", "Num": 2}],
        [{"CR": "1/2", "Num": 2}],
        [{"CR": "1/2", "Num": 1}, {"CR": "1/4", "Num": 1}, {"CR": "0", "Num": 1}]
    ],
}

level4 = {
    Difficulty.EASY: [
        [{"CR": "1/8", "Num": 1}, {"CR": "0", "Num": 2}],
        [{"CR": "1/4", "Num": 1}, {"CR": "0", "Num": 1}],
        [{"CR": "1/2", "Num": 1}]
    ],
    Difficulty.MEDIUM: [
        [{"CR": "1/4", "Num": 1}, {"CR": "1/8", "Num": 2}],
        [{"CR": "1", "Num": 1}]
    ],
    Difficulty.HARD: [
        [{"CR": "1/2", "Num": 1}, {"CR": "1/8", "Num": 2}],
        [{"CR": "1/4", "Num": 3}],
        [{"CR": "1/2", "Num": 2}]
    ],
    Difficulty.DEADLY: [
        [{"CR": "1", "Num": 1}, {"CR": "1/4", "Num": 1}],
        [{"CR": "1/2", "Num": 1}, {"CR": "1/4", "Num": 2}],
        [{"CR": "1/4", "Num": 2}, {"CR": "1/8", "Num": 4}]
    ],
}

level5 = {
    Difficulty.EASY: [
        [{"CR": "1/4", "Num": 1}, {"CR": "1/8", "Num": 2}],
        [{"CR": "1", "Num": 1}]
    ],
    Difficulty.MEDIUM: [
        [{"CR": "1", "Num": 1}, {"CR": "1/4", "Num": 1}],
        [{"CR": "1/4", "Num": 2}, {"CR": "1/8", "Num": 4}],
        [{"CR": "1/2", "Num": 1}, {"CR": "1/4", "Num": 1}]
    ],
    Difficulty.HARD: [
        [{"CR": "2", "Num": 1}],
        [{"CR": "1", "Num": 1}, {"CR": "1/4", "Num": 2}],
        [{"CR": "1/2", "Num": 3}],
        [{"CR": "1/4", "Num": 3}, {"CR": "1/8", "Num": 4}]
    ],
    Difficulty.DEADLY: [
        [{"CR": "1/2", "Num": 4}],
        [{"CR": "3", "Num": 1}],
        [{"CR": "2", "Num": 1}, {"CR": "1/2", "Num": 1}],
        [{"CR": "1", "Num": 2}, {"CR": "1/4", "Num": 1}],
        [{"CR": "1/2", "Num": 3}, {"CR": "1/4", "Num": 3}]
    ],
}

level6 = {
    Difficulty.EASY: [
        [{"CR": "1", "Num": 1}],
        [{"CR": "1/2", "Num": 1}, {"CR": "1/4", "Num": 1}],
        [{"CR": "1/4", "Num": 2}, {"CR": "1/8", "Num": 1}]
    ],
    Difficulty.MEDIUM: [
        [{"CR": "1", "Num": 1}, {"CR": "1/2", "Num": 1}],
        [{"CR": "1/2", "Num": 2}, {"CR": "1/4", "Num": 1}],
        [{"CR": "2", "Num": 1}]
    ],
    Difficulty.HARD: [
        [{"CR": "1", "Num": 2}],
        [{"CR": "1/2", "Num": 3}, {"CR": "1/4", "Num": 1}],
        [{"CR": "2", "Num": 1}, {"CR": "1/4", "Num": 1}],
        [{"CR": "1/2", "Num": 4}]
    ],
    Difficulty.DEADLY: [
        [{"CR": "2", "Num": 1}, {"CR": "1", "Num": 1}],
        [{"CR": "2", "Num": 1}, {"CR": "1/4", "Num": 2}],
        [{"CR": "4", "Num": 1}]
    ],
}

level7 = {
    Difficulty.EASY: [
        [{"CR": "1", "Num": 1}],
        [{"CR": "1/4", "Num": 3}],
        [{"CR": "1/2", "Num": 2}]
    ],
    Difficulty.MEDIUM: [
        [{"CR": "2", "Num": 1}],
        [{"CR": "1", "Num": 1}, {"CR": "1/4", "Num": 2}],
        [{"CR": "1/2", "Num": 3}],
        [{"CR": "1/4", "Num": 3}, {"CR": "1/8", "Num": 4}]
    ],
    Difficulty.HARD: [
        [{"CR": "1/2", "Num": 4}],
        [{"CR": "3", "Num": 1}],
        [{"CR": "2", "Num": 1}, {"CR": "1/2", "Num": 1}],
        [{"CR": "1", "Num": 2}, {"CR": "1/4", "Num": 1}]
    ],
    Difficulty.DEADLY: [
        [{"CR": "2", "Num": 1}, {"CR": "1/2", "Num": 2}],
        [{"CR": "4", "Num": 1}],
        [{"CR": "2", "Num": 2}]
    ],
}

level8 = {
    Difficulty.EASY: [
        [{"CR": "1/2", "Num": 1}, {"CR": "1/8", "Num": 3}],
        [{"CR": "1", "Num": 1}, {"CR": "1/8", "Num": 1}],
        [{"CR": "1", "Num": 1}, {"CR": "1/4", "Num": 1}]
    ],
    Difficulty.MEDIUM: [
        [{"CR": "1", "Num": 2}],
        [{"CR": "1/2", "Num": 3}, {"CR": "1/4", "Num": 1}],
        [{"CR": "2", "Num": 1}, {"CR": "1/4", "Num": 1}],
        [{"CR": "1/2", "Num": 4}]
    ],
    Difficulty.HARD: [
        [{"CR": "2", "Num": 1}, {"CR": "1", "Num": 1}],
        [{"CR": "2", "Num": 1}, {"CR": "1/4", "Num": 2}],
        [{"CR": "4", "Num": 1}]
    ],
    Difficulty.DEADLY: [
        [{"CR": "1", "Num": 4}],
        [{"CR": "1/2", "Num": 7}],
        [{"CR": "2", "Num": 1}, {"CR": "1", "Num": 2}]
    ],
}

level9 = {
    Difficulty.EASY: [
        [{"CR": "", "Num": 1}],
        []
    ],
    Difficulty.MEDIUM: [
        [],
        []
    ],
    Difficulty.HARD: [
        [],
        [],
        []
    ],
    Difficulty.DEADLY: [
        [],
        [],
        []
    ],
}

level10 = {
    Difficulty.EASY: [
        [{"CR": "", "Num": 1}],
        []
    ],
    Difficulty.MEDIUM: [
        [],
        []
    ],
    Difficulty.HARD: [
        [],
        [],
        []
    ],
    Difficulty.DEADLY: [
        [],
        [],
        []
    ],
}

level11 = {
    Difficulty.EASY: [
        [{"CR": "", "Num": 1}],
        []
    ],
    Difficulty.MEDIUM: [
        [],
        []
    ],
    Difficulty.HARD: [
        [],
        [],
        []
    ],
    Difficulty.DEADLY: [
        [],
        [],
        []
    ],
}

level12 = {
    Difficulty.EASY: [
        [{"CR": "", "Num": 1}],
        []
    ],
    Difficulty.MEDIUM: [
        [],
        []
    ],
    Difficulty.HARD: [
        [],
        [],
        []
    ],
    Difficulty.DEADLY: [
        [],
        [],
        []
    ],
}

level13 = {
    Difficulty.EASY: [
        [{"CR": "", "Num": 1}],
        []
    ],
    Difficulty.MEDIUM: [
        [],
        []
    ],
    Difficulty.HARD: [
        [],
        [],
        []
    ],
    Difficulty.DEADLY: [
        [],
        [],
        []
    ],
}

level14 = {
    Difficulty.EASY: [
        [{"CR": "", "Num": 1}],
        []
    ],
    Difficulty.MEDIUM: [
        [],
        []
    ],
    Difficulty.HARD: [
        [],
        [],
        []
    ],
    Difficulty.DEADLY: [
        [],
        [],
        []
    ],
}

level15 = {
    Difficulty.EASY: [
        [{"CR": "", "Num": 1}],
        []
    ],
    Difficulty.MEDIUM: [
        [],
        []
    ],
    Difficulty.HARD: [
        [],
        [],
        []
    ],
    Difficulty.DEADLY: [
        [],
        [],
        []
    ],
}

level16 = {
    Difficulty.EASY: [
        [{"CR": "", "Num": 1}],
        []
    ],
    Difficulty.MEDIUM: [
        [],
        []
    ],
    Difficulty.HARD: [
        [],
        [],
        []
    ],
    Difficulty.DEADLY: [
        [],
        [],
        []
    ],
}

level17 = {
    Difficulty.EASY: [
        [{"CR": "", "Num": 1}],
        []
    ],
    Difficulty.MEDIUM: [
        [],
        []
    ],
    Difficulty.HARD: [
        [],
        [],
        []
    ],
    Difficulty.DEADLY: [
        [],
        [],
        []
    ],
}

level18 = {
    Difficulty.EASY: [
        [{"CR": "", "Num": 1}],
        []
    ],
    Difficulty.MEDIUM: [
        [],
        []
    ],
    Difficulty.HARD: [
        [],
        [],
        []
    ],
    Difficulty.DEADLY: [
        [],
        [],
        []
    ],
}

level19 = {
    Difficulty.EASY: [
        [{"CR": "", "Num": 1}],
        []
    ],
    Difficulty.MEDIUM: [
        [],
        []
    ],
    Difficulty.HARD: [
        [],
        [],
        []
    ],
    Difficulty.DEADLY: [
        [],
        [],
        []
    ],
}

level20 = {
    Difficulty.EASY: [
        [{"CR": "", "Num": 1}],
        []
    ],
    Difficulty.MEDIUM: [
        [],
        []
    ],
    Difficulty.HARD: [
        [],
        [],
        []
    ],
    Difficulty.DEADLY: [
        [],
        [],
        []
    ],
}

duo_level1 = {
    Difficulty.EASY: level1[Difficulty.MEDIUM],
    Difficulty.MEDIUM: level1[Difficulty.DEADLY],
    Difficulty.HARD: level2[Difficulty.HARD],
    Difficulty.DEADLY: level2[Difficulty.DEADLY],
}

duo_level2 = {
    Difficulty.EASY: level2[Difficulty.MEDIUM],
    Difficulty.MEDIUM: level2[Difficulty.DEADLY],
    Difficulty.HARD: level6[Difficulty.EASY],
    Difficulty.DEADLY: level3[Difficulty.DEADLY],
}

duo_level3 = {
    Difficulty.EASY: level3[Difficulty.MEDIUM],
    Difficulty.MEDIUM: level6[Difficulty.EASY],
    Difficulty.HARD: level8[Difficulty.EASY],
    Difficulty.DEADLY: level11[Difficulty.EASY],
}

duo_level4 = {
    Difficulty.EASY: level4[Difficulty.MEDIUM],
    Difficulty.MEDIUM: level5[Difficulty.MEDIUM],
    Difficulty.HARD: level5[Difficulty.HARD],
    Difficulty.DEADLY: level12[Difficulty.EASY],
}

duo_level5 = {
    Difficulty.EASY: level5[Difficulty.MEDIUM],
    Difficulty.MEDIUM: level12[Difficulty.EASY],
    Difficulty.HARD: level8[Difficulty.HARD],
    Difficulty.DEADLY: level13[Difficulty.MEDIUM],
}

duo_level6 = {
    Difficulty.EASY: level6[Difficulty.MEDIUM],
    Difficulty.MEDIUM: level10[Difficulty.MEDIUM],
    Difficulty.HARD: level9[Difficulty.HARD],
    Difficulty.DEADLY: level10[Difficulty.DEADLY],
}

duo_level7 = {
    Difficulty.EASY: level7[Difficulty.MEDIUM],
    Difficulty.MEDIUM: level8[Difficulty.HARD],
    Difficulty.HARD: level13[Difficulty.MEDIUM],
    Difficulty.DEADLY: level13[Difficulty.HARD],
}

duo_level8 = {
    Difficulty.EASY: level8[Difficulty.MEDIUM],
    Difficulty.MEDIUM: level7[Difficulty.DEADLY],
    Difficulty.HARD: level15[Difficulty.MEDIUM],
    Difficulty.DEADLY: level15[Difficulty.HARD],
}

duo_level9 = {
    Difficulty.EASY: level9[Difficulty.MEDIUM],
    Difficulty.MEDIUM: level13[Difficulty.MEDIUM],
    Difficulty.HARD: level13[Difficulty.HARD],
    Difficulty.DEADLY: level12[Difficulty.DEADLY],
}

duo_level10 = {
    Difficulty.EASY: level10[Difficulty.MEDIUM],
    Difficulty.MEDIUM: level11[Difficulty.HARD],
    Difficulty.HARD: level14[Difficulty.HARD],
    Difficulty.DEADLY: level14[Difficulty.DEADLY],
}




single_pc_crs = [level1, level2, level3, level4, level5, level6, level7, level8, level9, level10, level11, level12, level13, level14, level15, level16, level17, level18]

duo_pc_crs = [duo_level1, duo_level2, duo_level3, duo_level4, duo_level5, duo_level6, duo_level7, duo_level8, duo_level9, duo_level10]