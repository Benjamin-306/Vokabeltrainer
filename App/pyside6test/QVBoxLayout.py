import sys

from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout
)

app = QApplication(sys.argv)

window =QWidget()
window.setWindowTitle("Layouts")
window.resize(400, 300)

layout = QVBoxLayout()

label = QLabel("Hello!")
button1 = QPushButton("Button 1")
button2 = QPushButton("Button 2")

layout.addWidget(label)
layout.addWidget(button1)
layout.addWidget(button2)

window.setLayout(layout)

window.show()

sys.exit(app.exec())