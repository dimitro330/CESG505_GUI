from PyQt6.QtWidgets import QFrame, QLabel, QLineEdit, QHBoxLayout, QVBoxLayout


class CardApp(QFrame): #inherits QFrame

    def __init__(self): # CardApp is now basically QFrame with preset settings
        super().__init__()

        self.initUI()
        self.set_defaults()
        self.show()

    def initUI(self): # initialize the widget
        # resize the app template on the screen
        self.resize(500, 200)
        self.move(300, 200)

        self.setWindowTitle('Business Card App')

        # add objects in the widget
        vlyt = QVBoxLayout(self) # read available size from self (parent) and create a vertical box layout

        # first row

        hlyt = QHBoxLayout() # create a horizontal box layout
        vlyt.addLayout(hlyt)
        #LB_name = QLabel("Name:",self) # label for Name
        #LB_name.move(10, 10)
        LB_name = QLabel("Name:")
        hlyt.addWidget(LB_name)

        #LE_name = QLineEdit(self) # input box for Name
        #LE_name.move(60, 10)
        # LE_name.resize(400, 12)
        LE_name = QLineEdit()
        hlyt.addWidget(LE_name)

        # second row

        hlyt = QHBoxLayout()  # create a horizontal box layout
        vlyt.addLayout(hlyt)

        LB_address = QLabel("Address:")
        hlyt.addWidget(LB_address)

        LE_address = QLineEdit()
        hlyt.addWidget(LE_address)



    def set_defaults(self):
        pass