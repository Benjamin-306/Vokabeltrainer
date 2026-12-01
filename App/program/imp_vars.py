UI_BACKGROUND_BLUE = "lightsteelblue"
PRIMARY_BLUE = "powderblue"
HOVER_BLUE = "lightblue"
PRESSED_BLUE = "lightskyblue"
TEXT_COLOR = "black"


button_style_main_menu = f"""
    QPushButton {{
        color: {TEXT_COLOR};
        background-color: {PRIMARY_BLUE};
        border: none;
        border-radius: 15px;
    }}

    QPushButton:hover {{
        background-color: {HOVER_BLUE};
    }}

    QPushButton:pressed {{
    background-color: {PRESSED_BLUE};
    padding-left: 3px;
    padding-top: 3px;
    }}
"""