from googletrans import LANGUAGES
from googletrans import Translator

for lang_code, lang_name in LANGUAGES.items():
    print(f"{lang_code}: {lang_name}")

translator = Translator()

text = "hello, how are you?"
translated_text = translator.translate(text=text, dest="ru", src="en").text
print(translated_text)