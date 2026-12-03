#--------------------------------->
#PySide6 Resources/Dependencies
#--------------------------------->
from PySide6.QtWidgets import (
    QWidget
)

#--------------------------------------->
#Internal Code Resources/Dependencies
#--------------------------------------->

from ui import layouts

import imp_vars


#---------------->
#Main Window
#---------------->

def initialize_main_window():
    window = QWidget()
    window.setWindowTitle("Vokabeltrainer")
    window.resize(1200, 800)

    child_windows = {}

    def show_child_window(name, initializer):
        child_window = child_windows.get(name)
        if child_window is None:
            child_window = initializer()
            child_windows[name] = child_window

        child_window.showNormal()
        child_window.raise_()
        child_window.activateWindow()

    main_layout = layouts.main_layout(
        lambda: show_child_window("vocab", initialize_vocab_window),
        lambda: show_child_window("language", initialize_language_window),
        lambda: show_child_window("profile", initialize_profile_window),
    )

    window.setLayout(main_layout)
    window.setStyleSheet(f"background-color: {imp_vars.UI_BACKGROUND_BLUE};")

    return window

def initialize_vocab_window():
    window = QWidget()
    window.setWindowTitle("Vokabeltrainer - Vokabeln")
    window.resize(1200, 800)

    font = imp_vars.initialize_fonts()

    main_layout = layouts.vocab_layout(font)

    window.setLayout(main_layout)
    window.setStyleSheet(f"background-color: {imp_vars.UI_BACKGROUND_BLUE};")

    return window

def initialize_language_window():
    window = QWidget()
    window.setWindowTitle("Vokabeltrainer - Fächer")
    window.resize(1200, 800)

    font = imp_vars.initialize_fonts()

    main_layout = layouts.language_layout(font)

    window.setLayout(main_layout)
    window.setStyleSheet(f"background-color: {imp_vars.UI_BACKGROUND_BLUE};")

    return window

def initialize_profile_window():
    window = QWidget()
    window.setWindowTitle("Vokabeltrainer - Profil")
    window.resize(1200, 800)

    font = imp_vars.initialize_fonts()

    main_layout = layouts.profile_layout(font)

    window.setLayout(main_layout)
    window.setStyleSheet(f"background-color: {imp_vars.UI_BACKGROUND_BLUE};")

    return window