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

from ui import layouts

#---------------->
#Main Window
#---------------->

def initialize_main_window():
    window = QWidget()
    window.setWindowTitle("Vokabeltrainer")
    window.resize(1200, 800)

    main_layout = layouts.main_layout()

    window.setLayout(main_layout)
    window.setStyleSheet(f"background-color: {imp_vars.UI_BACKGROUND_BLUE};")

    return window