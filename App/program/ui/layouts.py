#--------------------------------->
#PySide6 Resources/Dependencies
#--------------------------------->

from PySide6.QtWidgets import (
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout
)

from PySide6.QtCore import Qt

#--------------------------------------->
#Internal Code Resources/Dependencies
#--------------------------------------->

from ui import widgets

import imp_vars

#-------------------------->
#Main layout - Rückgabe
#-------------------------->

def main_layout(vocab_window_callback, language_window_callback, profile_window_callback):

    main_layout = QVBoxLayout()

    rubik_italic = imp_vars.initialize_fonts()

    label = widgets.heading_label(rubik_italic, "Vokabeltrainer")

    button_layout_var = button_layout(rubik_italic, vocab_window_callback, language_window_callback, profile_window_callback)

    main_layout.addWidget(label, alignment=Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignTop)
    main_layout.addLayout(button_layout_var)

    return main_layout


#----------------------------------------------->
#Button layout - Rückgabe + Button Handling
#----------------------------------------------->

def button_layout(font, vocab_window_callback, language_window_callback, profile_window_callback):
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

    vocab_button.clicked.connect(vocab_window_callback)
    language_button.clicked.connect(language_window_callback)
    profile_button.clicked.connect(profile_window_callback)

    return button_layout

def vocab_layout(font):
    layout = QVBoxLayout()
    label = widgets.heading_label(font, "Vokabeltrainer - Vokabeln")

    vocab_second_layout_var = vocab_second_layout(font)

    layout.addWidget(label, alignment=Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignTop)
    layout.addLayout(vocab_second_layout_var, Qt.AlignmentFlag.AlignHCenter)

    return layout

def language_layout(font):
    layout = QVBoxLayout()
    label = widgets.heading_label(font, "Vokabeltrainer - Fächer")

    layout.addWidget(label, alignment=Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignTop)

    return layout

def profile_layout(font):
    layout = QVBoxLayout()
    label = widgets.heading_label(font, "Vokabeltrainer - Profil")

    layout.addWidget(label, alignment=Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignTop)

    return layout

def vocab_second_layout(font):
    layout = QHBoxLayout()

    vocab_directory_layout_var = vocab_directory_layout(font)
    vocab_last_layout_var = vocab_last_layout(font)

    layout.addLayout(vocab_directory_layout_var, Qt.AlignmentFlag.AlignLeft | Qt. AlignmentFlag.AlignTop)
    layout.addLayout(vocab_last_layout_var, Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignTop)

    return layout

def vocab_directory_layout(font):
    layout = QVBoxLayout()
    label = widgets.heading_label(font, "Ordner:")
    label.setStyleSheet(f"color: {imp_vars.TEXT_COLOR}; margin-top: 50px;")

    layout.addWidget(label, alignment=Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignTop)

    return layout

def vocab_last_layout(font):
    layout = QVBoxLayout()
    label = widgets.heading_label(font, "Letzte:")
    label.setStyleSheet(f"color: {imp_vars.TEXT_COLOR}; margin-top: 50px;")

    layout.addWidget(label, alignment=Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignTop)

    return layout