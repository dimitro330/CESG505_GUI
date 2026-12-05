from PyQt6.QtWidgets import QFrame, QLabel, QLineEdit, QGridLayout, QPushButton, QTextBrowser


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
        lyt = QGridLayout(self) # read available size from self (parent) and create a grid layout

        # first row
        LB_name = QLabel("Name:")
        lyt.addWidget(LB_name, 0, 0)

        self.LE_name = QLineEdit()
        lyt.addWidget(self.LE_name, 0, 1)

        # second row
        LB_address = QLabel("Address:")
        lyt.addWidget(LB_address, 1, 0)

        self.LE_address = QLineEdit()
        lyt.addWidget(self.LE_address, 1, 1)

        # third row
        LB_city = QLabel("City:")
        lyt.addWidget(LB_city, 2, 0)

        self.LE_city = QLineEdit()
        lyt.addWidget(self.LE_city, 2, 1)

        # fourth row
        LB_zip = QLabel("Zip:")
        lyt.addWidget(LB_zip, 3, 0)

        self.LE_zip = QLineEdit()
        lyt.addWidget(self.LE_zip, 3, 1)

        # fifth row
        LB_phone = QLabel("Phone:")
        lyt.addWidget(LB_phone, 4, 0)

        self.LE_phone = QLineEdit()
        lyt.addWidget(self.LE_phone, 4, 1)

        # add a viewer
        self.viewer = QTextBrowser()
        lyt.addWidget(self.viewer, 0, 2, 6, 1)

        # print push button
        PB_print = QPushButton("Print")
        lyt.addWidget(PB_print, 5, 0, 1, 2)

        # connect if push button is clicked
        PB_print.clicked.connect(self.on_print_clicked)
        self.LE_name.textEdited.connect(self.on_print_clicked)
        self.LE_address.textEdited.connect(self.on_print_clicked)
        self.LE_city.textEdited.connect(self.on_print_clicked)
        self.LE_zip.textEdited.connect(self.on_print_clicked)
        self.LE_phone.editingFinished.connect(self.on_print_clicked)

    def set_defaults(self):
        pass

    def on_print_clicked(self): # function to perform when print button is clicked
        #print("print button is clicked")
        name = self.LE_name.text()
        address = self.LE_address.text()
        city = self.LE_city.text()
        zip = self.LE_zip.text()
        phone = self.LE_phone.text()
        card = f"""
Name:    {name}
Address: {address}
City:    {city}, {zip}
Phone:   {phone}
"""
        #print(card)
        self.viewer.setText(card)