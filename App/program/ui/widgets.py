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

def heading_label(font, name):
    label = QLabel(name)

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
    vocab_button_font.setPointSize(48)
    vocab_button_font.setWeight(QFont.Weight.Medium)

    vocab_button.setFont(vocab_button_font)
    vocab_button.setStyleSheet(imp_vars.button_style_main_menu + """
        QPushButton {
            margin-left: 20px;
        }
    """)

    return vocab_button


#------------------------->
#Language Button Rückgabe
#------------------------->

def language_button(font):
    language_button = QPushButton("Fach")
    
    language_button_font = QFont()
    language_button_font.setFamily(font)
    language_button_font.setPointSize(48)
    language_button_font.setWeight(QFont.Weight.Medium)

    language_button.setFont(language_button_font)
    language_button.setStyleSheet(imp_vars.button_style_main_menu)

    return language_button


#------------------------->
#Profile Button Rückgabe
#------------------------->

def profile_button(font):
    profile_button = QPushButton("Profil")

    profile_button_font = QFont()
    profile_button_font.setFamily(font)
    profile_button_font.setPointSize(48)
    profile_button_font.setWeight(QFont.Weight.Medium)

    profile_button.setFont(profile_button_font)
    profile_button.setStyleSheet(imp_vars.button_style_main_menu + """
        QPushButton {
            margin-right: 20px;
        }
    """)

    return profile_button

def custom_button(font, text: str):
    custom_button = QPushButton(text)

    custom_button_font = QFont()
    custom_button_font.setFamily(font)
    custom_button_font.setPointSize(48)
    custom_button_font.setWeight(QFont.Weight.Medium)

    custom_button.setFont(custom_button_font)
    custom_button.setStyleSheet(imp_vars.button_style_main_menu)

    return custom_button