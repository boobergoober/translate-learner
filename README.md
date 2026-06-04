helloworld!

# ABOUT THIS APP:
This is a shrimple duolingo-like app with two functionalites:
 - read sentences in russian and then read the translated sentence in english
 - vocabulary tester where four options appear on screen and you have to select the correct one!

all code by me, Etienne Poli, with the exception of the translator which is ripped off of some forum

# ACTIVATE VENV:
source /home/etienne/Programs/translator/translate-learner/.venv/bin/activate

# DEACTIVATE VENV:
deactivate

# DOWNLOAD:
pip install -r requirements.txt

> .venv
> pip install googletrans
> pip install pyside6



# SCRIPTS
There are really only three scripts. One to parse through the original text, a second one to translate the parsed text, and a last one to make the translated and parsed game readable in a gameified way