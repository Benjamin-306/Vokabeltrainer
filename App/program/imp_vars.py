from PySide6.QtGui import QFontDatabase

def initialize_fonts():
    font_id = QFontDatabase.addApplicationFont("Rubik-Italic-VariableFont_wght.ttf")
    rubik_italic = QFontDatabase.applicationFontFamilies(font_id)[0]

    return rubik_italic

UI_BACKGROUND_BLUE = "lightsteelblue"
PRIMARY_BLUE = "powderblue"
HOVER_BLUE = "lightblue"
PRESSED_BLUE = "lightskyblue"
TEXT_COLOR = "black"


button_style_main_menu = f"""
    QPushButton {{
        color: {TEXT_COLOR};
        background-color: {PRIMARY_BLUE};
        border-width: 3px;
        border-style: solid;
        border-color: black;
        border-radius: 15px;
        padding: 4px
    }}

    QPushButton:hover {{
        background-color: {HOVER_BLUE};
    }}

    QPushButton:pressed {{
    background-color: {PRESSED_BLUE};
    padding-left: 7px;
    padding-top: 7px;
    }}
"""