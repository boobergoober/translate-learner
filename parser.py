#this code is to parse the short story into a "parsed" txt file. Each sentence will receive a line

print("this script works, helloworld!")

txt = open("tchekov-old-age.txt", "r")

all_sentences = []
counter = 0
point_counter = 0
last_point = 0
three_pointer = 0
four_pointer = 0

string_ = ""
for char in txt.read():
    counter += 1
    if char == "\n":
        print("linebreak")
    if char == "." and point_counter == 3 and counter != last_point + 2:
        point_counter +=1
        three_pointer += 1
        # go to last point, select the six characters before it and introduce a line break
        print("that was a three pointer folks!")
        trustring_ = ""
        for str_char in string_:
            if str_char == ".":
                all_sentences.append(trustring_)
                trustring_ = ""
            else:
                trustring_ = trustring_ + str_char
    elif char == "." and point_counter == 0:
        point_counter +=1
        last_point = counter
    elif char == "." and point_counter == 1 and counter == last_point +2:
        point_counter +=1
        last_point = counter
    elif char == "." and point_counter == 1 and counter != last_point +2:
        for str_char in string_:
            if str_char == ".":
                all_sentences.append(trustring_)
                trustring_ = ""
            else:
                trustring_ = trustring_ + str_char
    elif char == "." and point_counter == 2 and counter == last_point + 2:
        point_counter +=1
        last_point = counter
    elif char == "." and point_counter == 3 and counter == last_point + 2:
        point_counter +=1
        four_pointer += 1
        print("that was a four pointer folks!")
        string_ = string_[:-6]
        all_sentences.append(string_)
    elif char == ".":
        last_point = 0
        point_counter = 0
        string_ = string_ + char

txt.close()

print(three_pointer, " ", four_pointer)
print(all_sentences)