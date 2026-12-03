#--------------------------------->
#PySide6 Resources/Dependencies
#--------------------------------->

from PySide6.QtWidgets import (
    QVBoxLayout,
    QGridLayout
)

from PySide6.QtGui import QFontDatabase

from PySide6.QtCore import Qt

#--------------------------------------->
#Internal Code Resources/Dependencies
#--------------------------------------->

from ui import widgets

#-------------------------->
#Main layout - Rückgabe
#-------------------------->

def main_layout():
    font_id = QFontDatabase.addApplicationFont("Rubik-Italic-VariableFont_wght.ttf")
    rubik_italic = QFontDatabase.applicationFontFamilies(font_id)[0]

    main_layout = QVBoxLayout()

    label = widgets.heading_label(rubik_italic)

    button_layout_var = button_layout(rubik_italic)

    main_layout.addWidget(label, alignment=Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignTop)
    main_layout.addLayout(button_layout_var)

    return main_layout


#-------------------------->
#Button layout - Rückgabe
#-------------------------->

def button_layout(font):
    button_layout = QGridLayout()
    button_layout.setColumnStretch(0, 1)
    button_layout.setColumnStretch(1, 1)
    button_layout.setColumnStretch(2, 1)
    
    vocab_button = widgets.vocab_button(font)
    language_button = widgets.language_button(font)
    profile_button = widgets.profile_button(font)

    button_layout.addWidget(vocab_button, 0, 0, Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
    button_layout.addWidget(language_button, 0, 1, Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignVCenter)
    button_layout.addWidget(profile_button, 0, 2, Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)

    return button_layout