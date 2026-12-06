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

from logic import languages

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
    language_button_layout_var = language_button_layout(font)

    layout.addWidget(label, alignment=Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignTop)
    layout.addStretch()
    layout.addLayout(language_button_layout_var, Qt.AlignmentFlag.AlignHCenter)
    layout.addStretch()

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

def language_button_layout(font):
    layout = QGridLayout()
    layout.setHorizontalSpacing(20)
    layout.setVerticalSpacing(60)

    english = widgets.custom_button(font, "Englisch")
    french = widgets.custom_button(font, "Französisch")
    latin = widgets.custom_button(font, "Latein")
    spanish = widgets.custom_button(font, "Spanisch")
    physics = widgets.custom_button(font, "Physik")
    chemistry = widgets.custom_button(font, "Chemie")
    maths = widgets.custom_button(font, "Mathe")
    geography = widgets.custom_button(font, "Erkunde")

    layout.addWidget(english, 0, 0)
    layout.addWidget(french, 0, 1)
    layout.addWidget(latin, 0, 2)
    layout.addWidget(spanish, 0, 3)
    layout.addWidget(physics, 1, 0)
    layout.addWidget(chemistry, 1, 1)
    layout.addWidget(maths, 1, 2)
    layout.addWidget(geography, 1, 3)

    english.clicked.connect(lambda: languages.change_language("data/english"))
    french.clicked.connect(lambda: languages.change_language("data/french"))
    latin.clicked.connect(lambda: languages.change_language("data/latin"))
    spanish.clicked.connect(lambda: languages.change_language("data/spanish"))
    physics.clicked.connect(lambda: languages.change_language("data/physics"))
    chemistry.clicked.connect(lambda: languages.change_language("data/chemistry"))
    maths.clicked.connect(lambda: languages.change_language("data/maths"))
    geography.clicked.connect(lambda: languages.change_language("data/geography"))

    return layout
