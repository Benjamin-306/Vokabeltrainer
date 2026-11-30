import sys

from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QVBoxLayout
)

from PySide6.QtGui import QFontDatabase, QFont

from PySide6.QtCore import Qt

app = QApplication(sys.argv)

window = QWidget()
window.setWindowTitle("Vokabeltrainer")
window.resize(1200, 800)

main_layout = QVBoxLayout()

label = QLabel("Vokabeltrainer")

font_id = QFontDatabase.addApplicationFont("Rubik-Italic-VariableFont_wght.ttf")
rubik_italic = QFontDatabase.applicationFontFamilies(font_id)[0]

label_font = QFont()
label_font.setFamily(rubik_italic)
label_font.setPointSize(32)
label_font.setWeight(QFont.Weight.Black)
label_font.setUnderline(True)

label.setFont(label_font)
label.setStyleSheet("color: black;")

main_layout.addWidget(label, alignment=Qt.AlignHCenter | Qt.AlignTop)

window.setLayout(main_layout)
window.setStyleSheet("background-color: lightsteelblue;")

window.show()

sys.exit(app.exec())