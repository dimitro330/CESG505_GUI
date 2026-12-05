import sys
from PyQt6.QtWidgets import QApplication
#from card_app import CardApp
from card_app_grid import CardApp


def main():

    app = QApplication(sys.argv) # create an instance of an app

    w = CardApp() # create a widget to create the business card app

    sys.exit(app.exec())


if __name__ == '__main__':
    main()

