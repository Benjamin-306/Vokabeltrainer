import sys

#--------------------------------->
#PySide6 Resources/Dependencies
#--------------------------------->

from PySide6.QtWidgets import (
    QApplication
)

#--------------------------------------->
#Internal Code Resources/Dependencies
#--------------------------------------->

from ui import windows

#--------------->
#Application
#--------------->
def main():
    app = QApplication(sys.argv)

    window = windows.initialize_main_window()

    window.show()

    sys.exit(app.exec())

main()