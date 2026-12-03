#--------------------------------->
#PySide6 Resources/Dependencies
#--------------------------------->

from PySide6.QtWidgets import (
    QVBoxLayout,
    QHBoxLayout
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
    main_layout.addLayout(button_layout_var, Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignVCenter)


#-------------------------->
#Button layout - Rückgabe
#-------------------------->

def button_layout(font):
    button_layout = QHBoxLayout()
    
    vocab_button = widgets.vocab_button(font)

    button_layout.addWidget(vocab_button, alignment = Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignCenter)

    return button_layout