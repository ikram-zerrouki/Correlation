import sys
from PyQt5 import QtSvg
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *
def create_button(name,self):
    button = QPushButton(name,self)
    button.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
    button.setFixedWidth(141)
    button.setFixedHeight(18)
    button.setStyleSheet("QPushButton"
                             "{"
                             "border-radius: 20px;"
                             "font-size: 18px;"
                             "text-align: left;"
                             "font-family: Roboto;"
                             "font-weight: Medium;"
                             "background-color : #003BA3;"
                             "color: 'white';"
                             "}"
                             "QPushButton::pressed"
                             "{"
                             "background-color : #4A8CFF;"
                             "}"
                             )
    return button
def create_button2 (name, self) :
        button2 = QPushButton(name, self)
        button2.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        button2.setFixedWidth(200)
        button2.setFixedHeight(66)
        button2.setStyleSheet("QPushButton"
                             "{"
                             "border-radius: 0px;"
                             "font-size: 25px;"
                             "font-family: Libre Franklin;"
                             "font-weight: bold;"
                             "background-color : #003BA3;"
                             "color: 'white';"
                             "}"
                             "QPushButton::pressed"
                             "{"
                             "background-color : #4A8CFF;"
                             "}"
                             )
        return button2
def upload_text(self):
    text = QLabel("What is your number?",self)
    text.setFixedHeight(82)
    text.setFixedWidth(656)
    text.setWordWrap(True)
    text.setStyleSheet(
        "font-family: Libre Franklin;"+
        "font-size: 50px;"+
        "font-weight: bold;"+
        "color: '#003BA3';"+
        "padding: 0px;"
    )
    return text
class Chiffra(QWidget):
    def __init__(self):
        super().__init__()
        self.resize(1440,1024)
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Chiffra')
        white = QtSvg.QSvgWidget('./images/white.svg', self) #white rectangle
        #white.move(0,0)
        sidebar = QtSvg.QSvgWidget('./images/sidebar.svg', self) #white rectangle
        sidebar.move(0,0)
        line = QtSvg.QSvgWidget('./images/line.svg', self) #white rectangle
        line.move(300,200)
        detectIcon= QtSvg.QSvgWidget('./images/detectBox9.svg',self)
        detectIcon.move(512,250)
        text = upload_text(self) #what is your number text
        text.move(784,83)
        #icons
        menu_icon= QtSvg.QSvgWidget('./images/menu.svg',self)
        menu_icon.move(15,165)
        about_icon= QtSvg.QSvgWidget('./images/about.svg',self)
        about_icon.move(16,214)
        help_icon= QtSvg.QSvgWidget('./images/help.svg',self)
        help_icon.move(16,261)
        contact_icon= QtSvg.QSvgWidget('./images/contact.svg',self)
        contact_icon.move(16,312)
        logoIcon = QtSvg.QSvgWidget('./images/logo.svg',self)
        logoIcon.move(17, 35)

        self.setWindowIcon(QIcon("./images/logo2.png"))
        self.setWindowIconText("logo")

        #buttons
        menu = create_button("Menu",self)
        menu.move(72,165)
        #start.clicked.connect(start_page)
        help = create_button("Help",self)
        help.move(72,214)
        #help.clicked.connect(help_page)
        contact = create_button("Contact us",self)
        contact.move(72,261)
        #contact.clicked.connect(contact_page)
        about = create_button("About us",self)
        about.move(72,312)
        #about.clicked.connect(about_page)
        tryButton = create_button2("Try Again", self)
        tryButton.move(1100,625)

        self.show()

        # MAIN
if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = QWidget()
    home = Chiffra()
    sys.exit(app.exec_())