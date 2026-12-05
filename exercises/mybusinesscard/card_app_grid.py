from PyQt6.QtWidgets import QFrame, QLabel, QLineEdit, QGridLayout, QPushButton, QTextBrowser, QComboBox, QMessageBox
from datetime import date, datetime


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

        # Name
        LB_name = QLabel("Name:")
        lyt.addWidget(LB_name, 0, 0)

        self.LE_name = QLineEdit()
        lyt.addWidget(self.LE_name, 0, 1, 1, 3)

        # DOB
        LB_dob = QLabel("DOB (YYYY-MM-DD):")
        lyt.addWidget(LB_dob, 1, 0)

        # Combobox for year
        self.CB_year = QComboBox()
        self.CB_year.setEditable(True) # allow to edit the combo box for the birthyear
        self.CB_year.lineEdit().setMaxLength(4) # set max input to 4 digits
        self.CB_year.setCurrentText(str(date.today().year)) # set default as the current year
        lyt.addWidget(self.CB_year, 1, 1)

        # Combobox for month
        self.CB_month = QComboBox()
        self.CB_month.addItems(["{:02d}".format(i+1) for i in range(12)]) # options for month
        lyt.addWidget(self.CB_month, 1, 2)

        # Combobox for date
        self.CB_date = QComboBox()
        self.CB_date.addItems(["{:02d}".format(i+1) for i in range(31)])  # options for date
        lyt.addWidget(self.CB_date, 1, 3)

        # Email
        LB_email = QLabel("Email:")
        lyt.addWidget(LB_email, 2, 0)

        self.LE_email = QLineEdit()
        lyt.addWidget(self.LE_email, 2, 1, 1, 3)

        # Address
        LB_address = QLabel("Address:")
        lyt.addWidget(LB_address, 3, 0)

        self.LE_address = QLineEdit()
        lyt.addWidget(self.LE_address, 3, 1, 1, 3)

        # City
        LB_city = QLabel("City:")
        lyt.addWidget(LB_city, 4, 0)

        self.LE_city = QLineEdit()
        lyt.addWidget(self.LE_city, 4, 1, 1, 3)

        # Zip
        LB_zip = QLabel("Zip:")
        lyt.addWidget(LB_zip, 5, 0)

        self.LE_zip = QLineEdit()
        lyt.addWidget(self.LE_zip, 5, 1, 1, 3)

        # Phone
        LB_phone = QLabel("Phone:")
        lyt.addWidget(LB_phone, 6, 0)

        self.LE_phone = QLineEdit()
        lyt.addWidget(self.LE_phone, 6, 1, 1, 3)

        # add a viewer
        #self.viewer = QTextBrowser()
        #lyt.addWidget(self.viewer, 0, 4, 8, 1)

        # print push button
        PB_print = QPushButton("Print")
        lyt.addWidget(PB_print, 7, 0, 1, 4)

        # connect if push button is clicked
        #PB_print.clicked.connect(self.on_print_clicked)
        # Create a pop-up of the printed business card if push button is clicked
        PB_print.clicked.connect(self.on_print_clicked_message)
        # signals for when test editors or combobox has changed
        '''
        self.LE_name.editingFinished.connect(self.on_print_clicked)
        self.CB_year.currentTextChanged.connect(self.on_print_clicked)
        self.CB_month.textActivated.connect(self.on_print_clicked)
        self.CB_date.textActivated.connect(self.on_print_clicked)
        self.LE_email.editingFinished.connect(self.on_print_clicked)
        self.LE_address.editingFinished.connect(self.on_print_clicked)
        self.LE_city.editingFinished.connect(self.on_print_clicked)
        self.LE_zip.editingFinished.connect(self.on_print_clicked)
        self.LE_phone.editingFinished.connect(self.on_print_clicked)
        '''

    def set_defaults(self):
        pass

    def on_print_clicked(self): # function to perform when print button is clicked
        #print("print button is clicked")
        # obtain variables to print to the business card
        name = self.LE_name.text()
        dob_year = self.CB_year.currentText()
        dob_month = self.CB_month.currentText()
        dob_date = self.CB_date.currentText()
        email = self.LE_email.text()
        address = self.LE_address.text()
        city = self.LE_city.text()
        zip = self.LE_zip.text()
        phone = self.LE_phone.text()
        # calculate age from DOB
        today = date.today()
        birthdate = date(int(dob_year), int(dob_month), int(dob_date))
        age = (
                today.year
                - birthdate.year
                - ((today.month, today.day) < (birthdate.month, birthdate.day))
        )
        card = f"""
Name:    {name}
DOB:     {dob_year}-{dob_month}-{dob_date}
Age:     {age}
Email:   {email}
Address: {address}
City:    {city}, {zip}
Phone:   {phone}
"""
        #print(card)
        self.viewer.setText(card)

    def on_print_clicked_message(self):  # pop-up function to perform when print button is clicked
        # print("print button is clicked")
        # obtain variables to print to the business card
        name = self.LE_name.text()
        dob_year = self.CB_year.currentText()
        dob_month = self.CB_month.currentText()
        dob_date = self.CB_date.currentText()
        email = self.LE_email.text()
        address = self.LE_address.text()
        city = self.LE_city.text()
        zip = self.LE_zip.text()
        phone = self.LE_phone.text()
        # calculate age from DOB
        today = date.today()
        birthdate = date(int(dob_year), int(dob_month), int(dob_date))
        age = (
                today.year
                - birthdate.year
                - ((today.month, today.day) < (birthdate.month, birthdate.day))
        )
        card = f"""
        Name:    {name}
        Age:     {age}
        Email:   {email}
        Address: {address}
        City:    {city}, {zip}
        Phone:   {phone}
        """
        popup = QMessageBox.information(self,"Business Card",card,QMessageBox.StandardButton.Ok)