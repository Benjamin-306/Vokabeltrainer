import sys

from PySide6.QtWidgets import QApplication, QMainWindow, QLabel, QPushButton, QLineEdit

def clicked():
    print("The button was clicked!")

def show():
    print(input.text())

app = QApplication(sys.argv)

window = QMainWindow()
window.setWindowTitle("Vokabeltrainer")
window.resize(800, 600)

window.show()

label = QLabel("Hello World!")
label.resize(300, 100)

label.show()

button = QPushButton("Click me")
button.clicked.connect(clicked)
button.resize(300, 100)

button.show()

input = QLineEdit()
input.setPlaceholderText("Enter something here...")
input.resize(300, 50)

input.show()

sys.exit(app.exec())