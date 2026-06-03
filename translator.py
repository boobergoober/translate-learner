from googletrans import LANGUAGES
from googletrans import Translator

print("here")

async def translate_text(to_be_translated):
    translator = Translator()
    return await translator.translate(to_be_translated, dest="en", src="ru")

results = open("tchekov_translated.txt", "w")
text = open("tchekov_parsed.txt", "r")
word_results = open("tchekov_translated_words.txt", "w")
word_text = open("tchekov_parsed_words.txt", "r")

print("now here")

async def main():
    for sentence in text:
        print(sentence)
        translated = await translate_text(sentence)
        results.write(translated.text)
        results.write("\n")
    for word in word_text:
        print(word)
        translated = await translate_text(word)
        word_results.write(translated.text)
        word_results.write("\n")

import asyncio
asyncio.run(main())

results.close()
text.close()
word_results.close()
word_text.close()

#suppose I am looking forward to reading lord of the rings. Am currently waiting for it to stop translating. My parser spat some weird shit out lol.
#Ok holy moly 180lines is alot. It just keeps on going!

#I do apoligize that part of this code was written by chatGPT. Actually the most important (async and stuff) part was. Well, just chat would be a lie. It was a combination of a stackoverflow copy pasted code, with a layer of correction GPT on top. So he just read more stackoverflow articles than I did. I'm still disappointed in myself.
#as proud as I am of my resilience, I do NOT have the brainpower to figure this entire googletrans library today. TT I just want to get this stuff translated man. I should probably look into this later on.
#took like 15mins to translate everything so be careful lol