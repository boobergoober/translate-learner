from googletrans import LANGUAGES
from googletrans import Translator

print("here")

async def translate_text(to_be_translated):
        translator = Translator()
        return await translator.translate(to_be_translated, dest="en", src="ru")

class Translator_class():

    def __init__(self):
        self.results = ""
        self.text = ""
        self.word_results = ""
        self.word_text = ""

    def set_file_name(self, file):
        self.results = open(f"{file}_translated.txt", "w")
        self.text = open(f"{file}_parsed.txt", "r")
        self.word_results = open(f"{file}_translated_words.txt", "w")
        self.word_text = open(f"{file}_parsed_words.txt", "r")

    print("now here")

    async def main(self):
        for sentence in self.text:
            print(sentence)
            translated = await translate_text(sentence)
            self.results.write(translated.text)
            self.results.write("\n")
        for word in self.word_text:
            print(word)
            translated = await translate_text(word)
            self.word_results.write(translated.text)
            self.word_results.write("\n")

    async def close(self):
        self.results.close()
        self.text.close()
        self.word_results.close()
        self.word_text.close()



#suppose I am looking forward to reading lord of the rings. Am currently waiting for it to stop translating. My parser spat some weird shit out lol.
#Ok holy moly 180lines is alot. It just keeps on going!

#I do apoligize that part of this code was written by chatGPT. Actually the most important (async and stuff) part was. Well, just chat would be a lie. It was a combination of a stackoverflow copy pasted code, with a layer of correction GPT on top. So he just read more stackoverflow articles than I did. I'm still disappointed in myself.
#as proud as I am of my resilience, I do NOT have the brainpower to figure this entire googletrans library today. TT I just want to get this stuff translated man. I should probably look into this later on.
#took like 15mins to translate everything so be careful lol