#this code is to parse the short story into a "parsed" txt file. Each sentence will receive a line

print("this script works, helloworld!")

txt = open("tchekov-old-age.txt", "r")

all_sentences = []
counter = 0
point_counter = 0
last_point = 0
three_pointer = 0
four_pointer = 0

_string = ""
for char in txt.read():
    counter += 1
    _string += char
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

print(three_pointer, " ", four_pointer)
print(all_sentences)

f = open("tchekov_parsed.txt", "w")
for sentence in all_sentences:
    sentence = sentence.strip()
    if len(sentence) < 2: continue
    if sentence[0] == '"': sentence = sentence[1:]
    if sentence[0] == '«': sentence = sentence[1:]
    if sentence[:2] == '» ': sentence = sentence[2:]
    f.write(sentence)
    f.write("\n") 

f.close()

#now that I did the parser I can move on to translating the text