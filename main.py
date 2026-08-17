from nicegui import ui

from combat_builder import build_encounter
from constants import Difficulty
from tabulation import roll_tsat1_keywords, roll_tsat2_keywords, roll_combined_keywords, roll_tavern
from dungeon_builder import dungeon_generation_page
from hex_crawler import hex_crawler_page

def root():
    ui.page_title = "RPG~"
    ui.label("RPG GENERATORS~")
    with ui.tabs() as tabs:
        ui.tab('tables', label="General Tables")
        ui.tab('hexcrawl', label="Hex Crawling")
        ui.tab('dungeon', label="Dungeon Maker")
    ui.separator()
    with ui.tab_panels(tabs, value='tables').classes('w-full'):
        with ui.tab_panel('tables'):
            main()
        with ui.tab_panel('hexcrawl'):
            hex_crawler_page()
        with ui.tab_panel('dungeon'):
            dungeon_generation_page()

    # ui.sub_pages({'/': main, '/tables': tables})

def main():
    settings = {
        "num_words_tsat1_keywords": 2,
        "num_words_tsat2_keywords": 2,
        "num_words_combined_keywords": 2,
        "player_level": 1,
        "difficulty": Difficulty.MEDIUM,
        "two_pcs": False,
        "enemy_list": "undead",
        "magic_item_rarity": "uncommon",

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
                ui.button(text="roll", on_click=lambda: update_keywords_label(tsat1_keywords_label, roll_tsat1_keywords, int(settings['num_words_tsat1_keywords'])))
            tsat1_keywords_label = ui.label("main page content")
        with ui.card(align_items="center"):
            ui.markdown("###TSAT2 Keywords")
            with ui.row(align_items="end"):
                ui.number(
                    label="# of words",
                    value=2,
                    min=1,
                ).bind_value(settings, "num_words_tsat2_keywords")
                ui.button(text="roll", on_click=lambda: update_keywords_label(tsat2_keywords_label, roll_tsat2_keywords, int(settings['num_words_tsat2_keywords'])))
            tsat2_keywords_label = ui.label("main page content")
        with ui.card(align_items="center"):
            ui.markdown("###All Keywords")
            with ui.row(align_items="end"):
                ui.number(
                    label="# of words",
                    value=2,
                    min=1,
                ).bind_value(settings, "num_words_combined_keywords")
                ui.button(text="roll", on_click=lambda: update_keywords_label(combined_keywords_label, roll_combined_keywords, int(settings['num_words_combined_keywords'])))
            combined_keywords_label = ui.label("main page content")
    with ui.card(align_items="center"):
        ui.markdown("##Combat")
        with ui.card():
            ui.label("Combat Setup")
            ui.checkbox("Two PCs", value=False).bind_value(settings, "two_pcs")
            with ui.row():
                ui.number(label="Player Level", value=1).bind_value(settings, "player_level")
                ui.select(label="Difficulty", options=[Difficulty.EASY, Difficulty.MEDIUM, Difficulty.HARD, Difficulty.DEADLY]).bind_value(settings, "difficulty")
                # with ui.dropdown_button("Select Difficulty", auto_close=True, value=settings['difficulty']).bind_value(settings, "difficulty"):
                #     ui.item(Difficulty.EASY)
                #     ui.item(Difficulty.MEDIUM)
                #     ui.item(Difficulty.HARD)
                #     ui.item(Difficulty.DEADLY)
            ui.select(label="Enemy List", options=["undead", "coastal"]).bind_value(settings, "enemy_list") 
            # with ui.dropdown_button("Select Enemy List", value=settings['enemy_list']):
            #     ui.item("undead")
            ui.button("Generate!", on_click=lambda: update_encounter(encounter, settings['player_level'], settings['difficulty'], settings['enemy_list'], settings['two_pcs']))
            encounter = ui.label("...")
    with ui.row():
        with ui.card(align_items="center"):
            ui.markdown("###Magic Items")

            ui.button("")
    with ui.card(align_items="center"):
        ui.markdown("##In Town")
        with ui.row():
            with ui.card():
                ui.markdown("###Taverns")
                ui.button("Generate Tavern", on_click=lambda: set_markdown(tavern, roll_tavern))
                tavern = ui.markdown("...")


def tables():
    ui.label("tablesssssssss")


def update_keywords_label(label, set_text, num=2):
    label.text = set_text(num)

def update_encounter(label, player_level, difficulty, enemy_list, two_pcs):
    encounter = build_encounter(int(player_level), difficulty, enemy_list, two_pcs)
    label.text = encounter

def set_label(label, text_generator):
    label.text = text_generator()

def set_markdown(mkd, text_generator, hashes=''):
    mkd.content = hashes + text_generator()


ui.run(root)