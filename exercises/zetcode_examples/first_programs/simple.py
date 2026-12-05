#!/usr/bin/python

"""
ZetCode PyQt6 tutorial

In this example, we create a simple
window in PyQt6.

Author: Jan Bodnar
Website: zetcode.com
"""


import sys
from PyQt6.QtWidgets import QApplication, QWidget


def main():

    app = QApplication(sys.argv) # create an instance of an app

    w = QWidget() # create a widget (ie GUI display)
    w.resize(250, 200) # 250 pixels wide, 200 pixels down
    w.move(300, 300) # move 300 to the right, 300 down

    w.setWindowTitle('Simple') # sets window title
    w.show() # displays the widget

    sys.exit(app.exec())


if __name__ == '__main__':
    main()

