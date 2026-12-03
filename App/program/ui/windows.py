#--------------------------------->
#PySide6 Resources/Dependencies
#--------------------------------->
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout
)

from PySide6.QtGui import QFontDatabase

from PySide6.QtCore import Qt

#--------------------------------------->
#Internal Code Resources/Dependencies
#--------------------------------------->

import imp_vars

from ui import widgets

#---------------->
#Main Window
#---------------->

def initialize_main_window():
    window = QWidget()
    window.setWindowTitle("Vokabeltrainer")
    window.resize(1200, 800)

    font_id = QFontDatabase.addApplicationFont("Rubik-Italic-VariableFont_wght.ttf")
    rubik_italic = QFontDatabase.applicationFontFamilies(font_id)[0]

    main_layout = QVBoxLayout()

    label = widgets.heading_label(rubik_italic)

    button_layout = QHBoxLayout()

    vocab_button = widgets.vocab_button(rubik_italic)

    button_layout.addWidget(vocab_button, alignment = Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignCenter)

    main_layout.addWidget(label, alignment=Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignTop)
    main_layout.addLayout(button_layout, Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignVCenter)


    window.setLayout(main_layout)
    window.setStyleSheet(f"background-color: {imp_vars.UI_BACKGROUND_BLUE};")

    return window