from nicegui import ui

from combat_builder import build_encounter
from constants import Difficulty
from tabulation import roll_tsat1_keywords, roll_tsat2_keywords

def root():
    ui.page_title = "RPG~"
    ui.label("RPG GENERATOR")
    ui.separator()
    ui.sub_pages({'/': main, '/tables': tables})

def main():
    settings = {
        "num_words_tsat1_keywords": 2,
        "num_words_tsat2_keywords": 2,
        "player_level": 1,
        "difficulty": Difficulty.MEDIUM,
        "two_pcs": False,
        "enemy_list": "undead",
    }
    with ui.row():
        with ui.card(align_items="center"):
            ui.markdown("###TSAT1 Keywords")
            with ui.row(align_items="end"):
                ui.number(
                    label="# of words",
                    value=2,
                    min=1,
                ).bind_value(settings, "num_words_tsat1_keywords")
                ui.button(text="roll", on_click=lambda: update_label(tsat1_keywords_label, roll_tsat1_keywords, int(settings['num_words_tsat1_keywords'])))
            tsat1_keywords_label = ui.label("main page content")
        with ui.card(align_items="center"):
            ui.markdown("###TSAT2 Keywords")
            with ui.row(align_items="end"):
                ui.number(
                    label="# of words",
                    value=2,
                    min=1,
                ).bind_value(settings, "num_words_tsat2_keywords")
                ui.button(text="roll", on_click=lambda: update_label(tsat2_keywords_label, roll_tsat2_keywords, int(settings['num_words_tsat2_keywords'])))
            tsat2_keywords_label = ui.label("main page content")
    with ui.card(align_items="center"):
        ui.markdown("##Combat")
        with ui.card():
            ui.label("Combat Setup")
            ui.checkbox("Two PCs", value=False).bind_value(settings, "two_pcs")
            with ui.row():
                ui.number(label="Player Level", value=1).bind_value(settings, "player_level")
                with ui.dropdown_button("Select Difficulty", auto_close=True, value=True).bind_value(settings, "difficulty"):
                    ui.item(Difficulty.EASY)
                    ui.item(Difficulty.MEDIUM)
                    ui.item(Difficulty.HARD)
                    ui.item(Difficulty.DEADLY)
            with ui.dropdown_button("Select Enemy List"):
                ui.item("undead")
            ui.button("Generate!", on_click=lambda: update_encounter(encounter, settings['player_level'], settings['difficulty'], settings['enemy_list'], settings['two_pcs']))
            encounter = ui.label("fight")


def tables():
    ui.label("tablesssssssss")


def update_label(label, set_text, num=2):
    label.text = set_text(num)

def update_encounter(label, player_level, difficulty, enemy_list, two_pcs):
    encounter = build_encounter(int(player_level), difficulty, enemy_list, two_pcs)
    label.text = encounter

ui.run(root)