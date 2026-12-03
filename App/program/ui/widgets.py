#--------------------------------->
#PySide6 Resources/Dependencies
#--------------------------------->

from PySide6.QtWidgets import (
    QLabel,
    QPushButton,
)

from PySide6.QtGui import QFont

#--------------------------------------->
#Internal Code Resources/Dependencies
#--------------------------------------->

import imp_vars


#------------------------->
#Heading Label Rückgabe
#------------------------->

def heading_label(font):
    label = QLabel("Vokabeltrainer")

    label_font = QFont()
    label_font.setFamily(font)
    label_font.setPointSize(32)
    label_font.setWeight(QFont.Weight.Black)
    label_font.setUnderline(True)

    label.setFont(label_font)
    label.setStyleSheet(f"color: {imp_vars.TEXT_COLOR};")

    return label

#------------------------->
#Vocab Button Rückgabe
#------------------------->

def vocab_button(font):
    vocab_button = QPushButton("Vokabeln")

    vocab_button_font = QFont()
    vocab_button_font.setFamily(font)
    vocab_button_font.setPointSize(32)
    vocab_button_font.setWeight(QFont.Weight.Medium)

    vocab_button.setFont(vocab_button_font)
    vocab_button.setStyleSheet(imp_vars.button_style_main_menu + """
        QPushButton {
            margin-left: 20px;
        }
    """)

    return vocab_button