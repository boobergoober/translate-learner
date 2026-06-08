#this code is to parse the short story into a "parsed" txt file. Each sentence will receive a line
point_counter = 0
last_point = 0

class Parser_Class():

    def parse_text(text_name):

        print("this script works, helloworld!")

        txt = open(f"{text_name}.txt", "r")

        all_sentences = []
        all_words = []
        counter = 0
        three_pointer = 0
        four_pointer = 0

        global point_counter
        global last_point

        _string = ""
        word = ""
        for char in txt.read():
            counter += 1
            _string += char
            word += char
            if " " in word:
                all_words.append(word)
                word = ""
            if "\n" in _string:
                _string = ""
            elif "?" in _string or "!" in _string:
                all_sentences.append(_string)
                _string = ""
            elif "— " in _string:
                print(_string)
                print(_string[:-2])
                _string = _string[:-2]
                all_sentences.append(_string)
                _string = ""
            if len(_string) < 7:
                continue
            potential = _string[-7:]
            if potential == ". . . .":
                _string = _string[:-7]
                all_sentences.append(_string)
                _string = ""
                four_pointer += 1
            elif potential[:-4] == "...":
                _string = _string[:-7]
                all_sentences.append(_string)
                _string = potential[-2:]
                three_pointer +=1
            elif potential[:-2] == ". . .":
                _string = _string[:-7]
                all_sentences.append(_string)
                _string = potential[-2:]
                three_pointer +=1
            elif "." not in potential and "." in _string:
                _string = _string[:-8]
                all_sentences.append(_string)
                _string = potential
                print("point")

        txt.close()

        final_words = [] #i swear this is not supposed to be this dramatic lol

        wrd = open(f"{text_name}_parsed_words.txt", "w")
        for word in all_words:
            word = word.strip()
            if word == ",":
                    continue
            actual_word = ""
            word = word.replace("\n", "")
            for char in word:
                if char == ".":
                    continue
                elif char == "—":
                    continue
                elif char == ",":
                    continue
                else:
                    actual_word += char
            if len(actual_word)<1:
                continue
            if actual_word in final_words:
                continue
            final_words.append(actual_word)
            print(actual_word)
            wrd.write(actual_word)
            wrd.write("\n")

        wrd.close()

        f = open(f"{text_name}_parsed.txt", "w")
        for sentence in all_sentences:
            sentence = sentence.strip()
            if len(sentence) < 2: continue
            if sentence[0] == '"': sentence = sentence[1:]
            if sentence[0] == '«': sentence = sentence[1:]
            if sentence[:2] == '» ': sentence = sentence[2:]
            f.write("\n") 

        f.close()

    def return_point_counter():
        global point_counter
        global last_point
        return (point_counter, last_point)

#now that I did the parser I can move on to translating the text