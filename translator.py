from googletrans import LANGUAGES
from googletrans import Translator

def translate_text(to_be_translated):
    translator = Translator()
    return translator.translate(to_be_translated, dest="en", src="ru")

results = open("tchekov_translated.txt", "w")
text = open("tchekov_parsed.txt", "r")

for sentence in text:
    print(sentence)
    results.write(translate_text(sentence).text)
    results.write("\n")

results.close()
text.close()

#biggest mystery is why we are not "async" anymore. I copied the async stuff from a website. Turns out I did not need it. Chat taught me a lesson, actually. I swear I use chat as little as possible! (first time for this project - and this is coming back to it after it used to work). What I was taught is to use my frontal brain cortex because that was really not a difficult mistake to spot in the end.
#suppose I am looking forward to reading lord of the rings. Am currently waiting for it to stop translating. My parser spat some weird shit out lol.
#Ok holy moly 180lines is alot. It just keeps on going!