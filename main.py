from PySide6.QtWidgets import QMainWindow, QApplication, QWidget, QVBoxLayout, QHBoxLayout, QSizePolicy, QPushButton; import sys
from PySide6.QtCore import Qt

class Calculator(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Calculator Using PySide6")
        self.setFixedHeight(500)
        self.setFixedWidth(600)

        self.wdg_central = QWidget()
        self.lyt_central = QVBoxLayout(self.wdg_central)
        self.setCentralWidget(self.wdg_central)

        self.top_widget = QWidget()
        self.top_lyt = QVBoxLayout(self.top_widget)
        self.top_widget.setObjectName("top")
        self.top_widget.setStyleSheet(" #top {background: red;}")
        self.top_widget.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        self.bottom_widget = QWidget()
        self.bottom_lyt = QVBoxLayout(self.bottom_widget)
        self.bottom_widget.setObjectName("bottom")
        self.bottom_widget.setStyleSheet(" #bottom {background: blue;}")
        self.bottom_widget.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)


        self.bottom_lyt.addWidget(self.painel())
        
        self.bottom_lyt.addWidget(self.painel())
        
        self.bottom_lyt.addWidget(self.painel())
        self.lyt.addWidget(self.number_button("7"))
        self.lyt.addWidget(self.number_button("8"))
        self.lyt.addWidget(self.number_button("9"))
        self.lyt.addWidget(self.number_button("X"))
        
        self.bottom_lyt.addWidget(self.painel())
        self.lyt.addWidget(self.number_button("4"))
        self.lyt.addWidget(self.number_button("5"))
        self.lyt.addWidget(self.number_button("6"))
        self.lyt.addWidget(self.number_button("-"))

        self.bottom_lyt.addWidget(self.painel())
        self.lyt.addWidget(self.number_button("1"))
        self.lyt.addWidget(self.number_button("2"))
        self.lyt.addWidget(self.number_button("3"))
        self.lyt.addWidget(self.number_button("+"))

        self.bottom_lyt.addWidget(self.painel())
        self.lyt.addWidget(self.number_button(","))
        self.lyt.addWidget(self.number_button("0"))
        self.lyt.addWidget(self.number_button(","))
        self.lyt.addWidget(self.number_button("="))


        self.lyt_central.addWidget(self.top_widget)
        self.lyt_central.addWidget(self.bottom_widget)

    def painel(self) -> QWidget:

        self.widget1 = QWidget()
        self.lyt = QHBoxLayout(self.widget1)
        self.widget1.setObjectName("widget1")
        self.widget1.setStyleSheet(" #widget1 {background: green;}")
        self.widget1.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        return self.widget1
    
    def number_button(self, text) -> QPushButton:

        self.number = QPushButton()
        self.number.setText(text)
        self.number.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.number.setObjectName("number")
        self.number.setStyleSheet("#number {backgroud-color: gray;}")

        self.number.clicked.connect(self.show())

        return self.number

    def show(self) -> str:
        mostra = self.number.getText()
        return mostra
        
app = QApplication(sys.argv)
window = Calculator()
window.show()
app.exec()