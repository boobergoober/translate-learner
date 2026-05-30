import asyncio
from googletrans import LANGUAGES
from googletrans import Translator

async def translate_text(to_be_translated):
    async with Translator() as translator:
        result = await translator.translate(to_be_translated, dest="ru", src="en")
        return result.text

results = open("tchekov_translated.txt", "w")
text = open("tchekov_parsed.txt", "r")

for sentence in text:
    print(sentence)
    results.write(asyncio.run(translate_text(sentence)))
    results.write("\n")

results.close()
text.close()