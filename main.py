# ---------------------------------------------------------------------------- #
#                                     Setup                                    #
# ---------------------------------------------------------------------------- #

import sys
import random
import parserprogram
import asyncio
import translator
from PySide6.QtCore import QSize, Qt
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtWidgets import QVBoxLayout, QHBoxLayout, QGridLayout, QStackedLayout
from PySide6.QtWidgets import QWidget, QPushButton, QLabel, QLineEdit, QDialog, QComboBox

# ---------------------------------------------------------------------------- #
#                                     Main                                     #
# ---------------------------------------------------------------------------- #

parsed = open("tchekov_parsed.txt", "r")
translated = open("tchekov_translated.txt", "r")
word_parsed = open("tchekov_parsed_words.txt", "r")
word_translated = open("tchekov_translated_words.txt", "r")

lines_count = 0
parsed_l = []
translated_l = []

for line in parsed:
    parsed_l.append(line)
    lines_count +=1

for line in translated:
    translated_l.append(line)

lines_count-1
list = []

for number in range(lines_count):
    gen_number = random.randint(0, lines_count)
    while gen_number in list:
        gen_number = random.randint(0, lines_count)
    list.append(gen_number)

lines_count = 0

words_en = []
words_ru = []
for word in word_parsed:
    words_ru.append(word)
    lines_count += 1

for word in word_translated:
    words_en.append(word)

print(words_en)

list2 = []
for number in range(lines_count):
    gen_number = random.randint(0, lines_count)
    while gen_number in list2:
        gen_number = random.randint(0, lines_count)
    list2.append(gen_number)

word_number = 0
number = 0

def return_russian():
    global number
    strin = parsed_l[list[number]]
    return strin

def return_russian_word():
    global word_number
    strin = words_ru[list2[word_number]]
    print(strin)
    return strin

def return_english():
    global number
    strin = translated_l[list[number]]
    number +=1
    return strin

def return_english_word():
    global word_number
    strin = words_en[list2[word_number]]
    word_number += 1
    return strin

def number_minus_one():
    global number
    number -=1

class MainWindow(QMainWindow):
    def __init__(self):
        # ---------------------------------------------------------------------------- #
        self.buttons_options = []
        self.wins = 0
        #GUI:

        super().__init__()
        self.setWindowTitle("GUI")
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
        self.createthirdwindow()
        self.createfourthwindow()
        #first window is midget
        

        #second window is briget
        self.current_layout.setCurrentIndex(0)

    # ---------------------------------------------------------------------------- #    
    def switch_window_to3(self):
        self.current_layout.setCurrentIndex(3)

    def switch_window_to2(self):
        self.current_layout.setCurrentIndex(2)

    def switch_window_to1(self):
        self.current_layout.setCurrentIndex(1)

    def switch_window_to0(self):
        self.current_layout.setCurrentIndex(0)
    
    def createfirstwindow(self):
        midget = QWidget()
        label = QLabel("read the russian text and if you want to re-read it click go back")
        label.setWordWrap(True)
        label.setAlignment(Qt.AlignCenter)
        hLayout = QHBoxLayout()
        first_button = QPushButton("profile 1") 
        second_button = QPushButton("profile 2")
        third_button = QPushButton("profile 3")
        hLayout.addWidget(first_button)
        hLayout.addWidget(second_button)
        hLayout.addWidget(third_button)

        first_button.clicked.connect(self.switch_window_to1) # self.button.released.connect(); self.windowTitleChanged.connect(); self.input.textChanged.connect(); etc
        second_button.clicked.connect(self.switch_window_to2) # self.button.released.connect(); self.windowTitleChanged.connect(); self.input.textChanged.connect(); etc
        third_button.clicked.connect(self.switch_window_to3)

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

        button_layout = QVBoxLayout()
        button_layout.addWidget(button)

        button.clicked.connect(self.switch_window_to0)

        layout.addLayout(middle_layout)
        layout.addLayout(button_layout)
        self.current_layout.addWidget(bridget)

    def createthirdwindow(self):
        thidget = QWidget()
        layout = QVBoxLayout(thidget)
        middle_layout = QHBoxLayout()

        self.wordLabel = QLabel("")
        self.wordLabel.setAlignment(Qt.AlignCenter)
        self.wordLabel.setWordWrap(True)
        self.wordLabel.setMinimumWidth(200)
        self.wordLabel.setTextInteractionFlags(Qt.TextSelectableByMouse)

        self.word_button = QPushButton("next")
        self.word_button.setMaximumWidth(80)
        self.word_button.clicked.connect(self.randomplusrealbuttons)

        #four button options
        self.option_one = QPushButton()
        self.option_two = QPushButton()
        self.option_three = QPushButton()
        self.option_four = QPushButton()

        self.option_one.clicked.connect(self.verifybutton_optionsone)
        self.option_two.clicked.connect(self.verifybutton_optionstwo)
        self.option_three.clicked.connect(self.verifybutton_optionsthree)
        self.option_four.clicked.connect(self.verifybutton_optionsfour)

        self.randomplusrealbuttons()

        grid_layout = QGridLayout()
        grid_layout.addWidget(self.option_one, 0, 0)
        grid_layout.addWidget(self.option_two, 0, 1)
        grid_layout.addWidget(self.option_three, 1, 0)
        grid_layout.addWidget(self.option_four, 1, 1)

        back_button = QPushButton("back")
        back_button.clicked.connect(self.word_minus_one)
        back_button.setMaximumWidth(80)

        middle_layout.addWidget(self.wordLabel)

        button = QPushButton("profile 0")

        button_layout = QHBoxLayout()   #its called button layout but its basically the bottom layout
        button_layout.addWidget(button)
        button_layout.addWidget(self.word_button)
        #button_layout.addWidget(back_button)

        button.clicked.connect(self.switch_window_to0)

        layout.addLayout(middle_layout)
        layout.addLayout(grid_layout)
        layout.addLayout(button_layout)
        self.current_layout.addWidget(thidget)

    def createfourthwindow(self):
        fourjet = QWidget()
        
        input_layout = QHBoxLayout()

        label = QLabel("give file name:")
        label.setWordWrap(True)
        label.setAlignment(Qt.AlignCenter)
        self.input_file_name = QLineEdit()

        input_layout.addWidget(label)
        input_layout.addWidget(self.input_file_name)
        
        hLayout = QHBoxLayout()
        first_button = QPushButton("profile 0") 
        translate_button = QPushButton("translate")
        hLayout.addWidget(first_button)
        hLayout.addWidget(translate_button)

        first_button.clicked.connect(self.switch_window_to0) # self.button.released.connect(); self.windowTitleChanged.connect(); self.input.textChanged.connect(); etc
        translate_button.clicked.connect(self.parse_file) # self.button.released.connect(); self.windowTitleChanged.connect(); self.input.textChanged.connect(); etc        

        layout = QVBoxLayout(fourjet)
        layout.addLayout(input_layout)
        layout.addLayout(hLayout)
        self.current_layout.addWidget(fourjet)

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
        if self.language_button.text() == "english":
            sentence = return_english()
            self.sentenceLabel.setText(sentence)
            self.language_button.setText("russian")
        elif self.language_button.text() == "russian":  
            self.sentenceLabel.setText(return_russian())
            self.language_button.setText("english")

    def word_minus_one(self):
        print("doin' smth sir")

    addScore = True

    def randomplusrealbuttons(self):

        global addScore
        addScore = True
        
        self.option_one.setStyleSheet("background-color: none")
        self.option_two.setStyleSheet("background-color: none")
        self.option_three.setStyleSheet("background-color: none")
        self.option_four.setStyleSheet("background-color: none")

        self.wordLabel.setText(return_russian_word())

        self.buttons_options = [self.option_one,self.option_two,self.option_three,self.option_four]
        realint = random.randint(0,3)
        realbutton = self.buttons_options[realint]
        self.buttons_options.pop(realint)

        for button in self.buttons_options:
            wordint = random.randint(0,lines_count)
            random_word = words_en[wordint]
            print(random_word)
            button.setText(random_word)
        
        realbutton.setText(return_english_word())
        print("completed?")

    def verifybutton_optionsone(self):
        if self.option_one not in self.buttons_options and addScore==True:
            self.wins += 1
        else: print("victor already shown!!")
        self.verifybutton_options()

    def verifybutton_optionstwo(self):
        if self.option_two not in self.buttons_options and addScore==True:
            self.wins += 1
        else: print("victor already shown!!")
        self.verifybutton_options()

    def verifybutton_optionsthree(self):
        if self.option_three not in self.buttons_options and addScore==True:
            self.wins += 1
        else: print("victor already shown!!")
        self.verifybutton_options()

    def verifybutton_optionsfour(self):
        if self.option_four not in self.buttons_options and addScore==True:
            self.wins += 1
        else: print("victor already shown!!")
        self.verifybutton_options()

    def verifybutton_options(self):

        global addScore
        addScore = False
        
        if self.option_one not in self.buttons_options:
            self.option_one.setStyleSheet("background-color: green")
        if self.option_two not in self.buttons_options:
            self.option_two.setStyleSheet("background-color: green")
        if self.option_three not in self.buttons_options:
            self.option_three.setStyleSheet("background-color: green")
        if self.option_four not in self.buttons_options:
            self.option_four.setStyleSheet("background-color: green")
        for button in self.buttons_options:
            button.setStyleSheet("background-color: red")
        self.setWindowTitle(f"wins: {self.wins}")

    def parse_file(self):
        print("parsa!!")
        self.file_name = self.input_file_name.text()
        print(self.file_name)
        if self.file_name == "":
            print("please input valid filename")
            return
        epic_fail = False
        try:
            parser = parserprogram.Parser_Class()
        except:
            print("parser initation failed")
        try:
            parser.parse_text(self.file_name)
        except:
            epic_fail = True
            print("something went wrong with the parser")
        try:
            if epic_fail == False:
                self.translate_file()
        except:
            print("translator went kaboom rico")

    def translate_file(self):
        if self.file_name == "":
            print("please input valid filename")
            return
        main = translator.Translator_class()
        try: 
            main.set_file_name(self.file_name)
        except:
            print("filename does not exist or is not compatible")
        try:
            asyncio.run(main.main())
        except:
            print("google translate error")
            main.close()
        
    # * Events
    def mouseReleaseEvent(self, event):
        if self.sentenceLabel.hasSelectedText():
            print(self.sentenceLabel.selectedText())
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


main = translator.Translator_class()

main.set_file_name()
asyncio.run(main.main())
main.close()