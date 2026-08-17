from nicegui import ui
from numpy.random import choice
from random import randint

import tables.dungeons as dg

fiver_settings = {
    "purpose": "",
    "layout_view": "",
    "entrance": "",
    "rooms": {
        "A": "",
        "B": "",
        "C": "",
        "D": "",
        "E": "",
    }
}
test1 = "this should"
test2 = "show up"
def dungeon_generation_page():

    ui.label("get ur dragons bc we're going dungeoning")
    with ui.tabs() as tabs:
        ui.tab('fiver', label="Five Room Dungeon")
        ui.tab('endless', label="Unbounded Dungeon")
    with ui.tab_panels(tabs, value="fiver").classes('w-full'):
        with ui.tab_panel('fiver').classes('w-full'):
            with ui.row(align_items="baseline").classes('w-full'):
                with ui.card(align_items="center"):
                    ui.markdown("###Dungeon Layout")
                    ui.button("Generate Dungeon")
                    ui.separator()
                    purpose_label = ui.label("")
                    layout_map = ui.mermaid('')
                    layout_label = ui.label("")
                with ui.card():
                    ui.markdown("####Room Details")
                    room_details_placeholder = ui.label("Click a room in the Dungeon Layout to see size and contents")
                    room_details = ui.label(f"{test1}\n{test2}")
            with ui.row(align_items="center"):
                with ui.column():
                    ui.markdown("###Helpful additional rolls")
                    ui.button(text="Generate loot")
                    ui.button(text="Generate keywords")
                    ui.button(text="Generate clue")
                    ui.button(text="Generate trap")
                with ui.card():
                    ui.markdown("*Generated stuff will go here*")

        with ui.tab_panel('endless'):
            ui.label("mega dungeon goes here")



# layout_label = "Marked room is dungeon entrance. Click on a room to see details."

def roll_fiver_dungeon():
    layout = dg.layouts[randint(0,len(dg.layouts)-1)]
    fiver_settings["layout_view"] = layout["blocks"]
    fiver_settings["entrance"] = layout["entry"]
    purpose = dg.purposes[randint(0,len(dg.purposes)-1)]
    fiver_settings["purpose"] = purpose
    a_content = dg.contents[randint(0,len(dg.contents)-1)][randint(0,5)]
    b_content = dg.contents[randint(0,len(dg.contents)-1)][randint(0,5)]
    c_content = dg.contents[randint(0,len(dg.contents)-1)][randint(0,5)]
    d_content = dg.contents[randint(0,len(dg.contents)-1)][randint(0,5)]
    e_content = dg.contents[randint(0,len(dg.contents)-1)][randint(0,5)]
    
    size_weights = [x['weight'] for x in dg.room_sizes]
    a_size = roll_room_size(size_weights)
    b_size = roll_room_size(size_weights)
    c_size = roll_room_size(size_weights)
    d_size = roll_room_size(size_weights)
    e_size = roll_room_size(size_weights)

    fiver_settings["rooms"]["A"] = f"{a_content}\n{a_size}"
    
def roll_room_size(weights):
    s = choice(dg.room_sizes, p=weights)
    l = 0
    for _ in range(s['width_num_rolls']):
        l += randint(1,s['width_die_type'])
    l += s['width_add']

    w = 0
    for _ in range(s['length_num_rolls']):
        w += randint(1,s['length_die_type'])
    w += s['length_add']
    
    return f"{l}x{w} squares"