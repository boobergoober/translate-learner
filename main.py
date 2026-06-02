# ---------------------------------------------------------------------------- #
#                                     Setup                                    #
# ---------------------------------------------------------------------------- #

import sys
import random
from PySide6.QtCore import QSize, Qt
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtWidgets import QVBoxLayout, QHBoxLayout, QGridLayout, QStackedLayout
from PySide6.QtWidgets import QWidget, QPushButton, QLabel, QLineEdit, QDialog, QComboBox

# ---------------------------------------------------------------------------- #
#                                     Main                                     #
# ---------------------------------------------------------------------------- #

parsed = open("tchekov_parsed.txt", "r")
translated = open("tchekov_translated.txt", "r")

lines_count = 0
parsed_l = []
for line in parsed:
    parsed_l.append(line)
    lines_count +=1

lines_count-1
list = []

for number in range(lines_count):
    gen_number = random.randint(0, lines_count)
    while gen_number in list:
        gen_number = random.randint(0, lines_count)
    list.append(gen_number)

translated_l = []

for line in translated:
    translated_l.append(line)

number = 0

def return_russian():
    global number
    strin = parsed_l[list[number]]
    return strin

def return_english():
    global number
    strin = translated_l[list[number]]
    number +=1
    return strin

def number_minus_one():
    global number
    number -=1

class MainWindow(QMainWindow):
    def __init__(self):
        # ---------------------------------------------------------------------------- #
        super().__init__()
        self.setWindowTitle("GUI Cheatsheet")
        self.setMinimumSize(300, 300)
        self.setMouseTracking(True)
        # self.setFixedSize(QSize(400, 300)) # .setMinimumSize(), .setMaximumSize()
        self.checked = True
        # ---------------------------------------------------------------------------- #

        # * Container
        container = QWidget()
        self.setCentralWidget(container)

        self.current_layout = QStackedLayout(container)

        self.createfirstwindow()
        self.createsecondwindow()
        #first window is midget
        

        #second window is briget
        self.current_layout.setCurrentIndex(0)

    # ---------------------------------------------------------------------------- #
    
    def switch_window_to1(self):
        self.current_layout.setCurrentIndex(1)

    def switch_window_to0(self):
        self.current_layout.setCurrentIndex(0)

    def createfirstwindow(self):
        midget = QWidget()
        label = QLabel("To read text out loud select it with your mouse and click anywhere on the window")
        label.setWordWrap(True)
        label.setAlignment(Qt.AlignCenter)
        hLayout = QHBoxLayout()
        self.first_button = QPushButton("profile 1") 
        hLayout.addWidget(self.first_button)

        self.first_button.clicked.connect(self.switch_window_to1) # self.button.released.connect(); self.windowTitleChanged.connect(); self.input.textChanged.connect(); etc

        layout = QVBoxLayout(midget)
        layout.addWidget(label)
        layout.addLayout(hLayout)
        self.current_layout.addWidget(midget)

    def createsecondwindow(self):
        bridget = QWidget()
        layout = QVBoxLayout(bridget)
        middle_layout = QHBoxLayout()

        self.sentenceLabel = QLabel(return_russian())
        self.sentenceLabel.setAlignment(Qt.AlignCenter)
        self.sentenceLabel.setWordWrap(True)
        self.sentenceLabel.setMinimumWidth(200)
        self.sentenceLabel.setTextInteractionFlags(Qt.TextSelectableByMouse)

        self.language_button = QPushButton("english")
        self.language_button.clicked.connect(self.reverse)
        self.language_button.setMaximumWidth(80)

        back_button = QPushButton("back")
        back_button.clicked.connect(self.number_minus_one_func)
        back_button.setMaximumWidth(80)

        middle_layout.addWidget(self.sentenceLabel)
        middle_layout.addWidget(self.language_button)
        middle_layout.addWidget(back_button)

        button = QPushButton("profile 0")

        button.clicked.connect(self.switch_window_to0)

        layout.addLayout(middle_layout)
        layout.addWidget(button)
        self.current_layout.addWidget(bridget)

    def number_minus_one_func(self):
        number_minus_one()
        if self.language_button.text() == "english":
            self.sentenceLabel.setText(return_english())
            self.language_button.setText("russian")
        elif self.language_button.text() == "russian": 
            self.sentenceLabel.setText(return_russian())
            self.language_button.setText("english")

    # * Slots1
    def dialog(self, checked):
        self.checked = checked # self.button.isChecked()
        print(f"Clicked! + {checked} + {self.checked}")
        self.button.setText("Clicked!")

        # * Dialog window
        dialog = QDialog(self)
        dialog.setWindowTitle("dialog window")
        dialog.setMinimumSize(275,150)
        layout = QVBoxLayout(dialog)
        text = QLabel("save")
        text.setAlignment(Qt.AlignCenter)
        layout.addWidget(text)

        dialog.exec()

    def reverse(self):
        print("reversing?")
        if self.language_button.text() == "english":
            self.sentenceLabel.setText(return_english())
            self.language_button.setText("russian")
        elif self.language_button.text() == "russian":  
            self.sentenceLabel.setText(return_russian())
            self.language_button.setText("english")

    # * Events
    def mouseReleaseEvent(self, event):
        print("mouse released")
        if self.sentenceLabel.hasSelectedText():
            print(self.sentenceLabel.selectedText())
        pass
        """if event.button() == Qt.MouseButton.LeftButton:
            self.label.setText("Left")
        else:
            self.label.setText("Not Left")
        super().mousePressEvent(event) # Continues to behave normal"""

# ---------------------------------------------------------------------------- #
#                                      Run                                     #
# ---------------------------------------------------------------------------- #

app = QApplication(sys.argv)
window = MainWindow()
window.show()
app.exec()

# ---------------------------------------------------------------------------- #
#                                Translator Code                               #
# ---------------------------------------------------------------------------- #
"""


for number in list:
    inp = input(f"this is the russian sentence: \n {parsed_l[number]}")
    if inp == "S" or inp == "n" or inp == "s" or inp == "stop" or inp == "N":
        break
    inp = input(f"this is the english sentence: \n {translated_l[number]}")
    if inp == "S" or inp == "n" or inp == "s" or inp == "stop" or inp == "N":
        break

parsed.close()
translated.close()"""