
purposes = ["lair", "tomb / crypt", "abandoned stronghold", "temple / shrine", "natural caves", "maze", "mine", "vault", "tower", "death trap"]

layouts = [
    {
        "blocks":
            '''
            block
                classDef block font-size:48px;
                columns 4
                A[["A"]] B C D
                space space space E
           ''',
        "entry": "A",
    },
    {
        "blocks": 
            '''
            block
                columns 4
                A[["A"]] B C D
                space space E space
            ''',
        "entry": "A",
    },
    {
        "blocks":
            '''
            block
                columns 4
                A B C D
                space E[["E"]] space space
            ''',
        "entry": "E",
    },
    {
        "blocks": 
            '''
            block
                columns 3
                A[["A"]] space space
                B C D
                space E space
            ''',
        "entry": "A",
    },
    {
        "blocks": 
            '''
            block
                columns 3
                space A[["A"]] space
                B C D
                space E space
            ''',
        "entry": "A",
    },
    {
        "blocks":
            '''
            block
                columns 3
                space space A
                B C D
                space E[["E"]] space
            ''',
        "entry": "E",
    },
    {
        "blocks":
            '''
            block
                columns 3
                A[["A"]] B C
                D space space
                E space space
            ''',
        "entry": "A",
    },
    {
        "blocks":
            '''
            block
                columns 4
                space space A[["A"]] B
                C D E space
            ''',
        "entry": "A",
    },
    {
        "blocks":
            '''
            block
                columns 3
                A B C[["C"]]
                D E space
            ''',
        "entry": "C",
    },
    {
        "blocks":
            '''
            block
                columns 4
                A B space space
                space C[["C"]] D E
            ''',
        "entry": "C",
    },
    {
        "blocks":
            '''
            block
                columns 3
                A B[["B"]] C
                space D space
                space E space
            ''',
        "entry": "B",
    },
    {
        "blocks":
            '''
            block
                columns 3
                space space A[["A"]]
                B C D
                E space space
            ''',
        "entry": "A",
    },
]


contents = [
    [
        "NPC",
        "Sentinel",
        "Atmosphere",
        "Explore",
        "Secret",
        "Separated",
    ],
    [
        "Puzzle",
        "Obstacle",
        "Trick",
        "Setback",
        "Device",
        "Betrayal",
    ],
    [
        "Trap",
        "Switch",
        "Environmental",
        "Timer",
        "Targets",
        "Gate",
    ],
    [
        "Treasure",
        "Weapons",
        "Narrative Beat",
        "Heal",
        "Lore",
        "Spells",
    ],
    [
        "Combat",
        "Boss",
        "Stealth",
        "Spawn",
        "Outmatched",
        "Injury",
    ],
    [
        "Roleplay",
        "Dispute",
        "Revelation",
        "Twist",
        "Escape",
        "Death",
    ]
]

room_sizes = [
    {
        "size": "tiny", "weight": .15, 
        "width_die_type": 1, "width_num_rolls": 1, "width_add": 0, 
        "length_die_type": 4, "length_num_rolls": 1, "length_add": 0,
    },
    {
        "size": "small", "weight": .25, 
        "width_die_type": 4, "width_num_rolls": 1, "width_add": 1,
        "length_die_type": 4, "length_num_rolls": 1, "length_add": 1,
    },
    {
        "size": "medium", "weight": .4, 
        "width_die_type": 4, "width_num_rolls": 2, "width_add": 0,
        "length_die_type": 4, "length_num_rolls": 2, "length_add": 0,
    },
    {
        "size": "large", "weight": .1, 
        "width_die_type": 6, "width_num_rolls": 2, "width_add": 0,
        "length_die_type": 6, "length_num_rolls": 2, "length_add": 0,
    },
    {
        "size": "huge", "weight": .1, 
        "width_die_type": 8, "width_num_rolls": 2, "width_add": 0,
        "length_die_type": 8, "length_num_rolls": 2, "length_add": 0,
    },
]