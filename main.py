import random

parsed = open("tchekov_parsed.txt", "r")
translated = open("tchekov_translated.txt", "r")

lines_count = 0
parsed_l = []
for line in parsed:
    parsed_l.append(line)
    lines_count +=1

lines_count-1
list = []

for number in range(lines_count):
    gen_number = random.randint(0, lines_count)
    while gen_number in list:
        gen_number = random.randint(0, lines_count)
    list.append(gen_number)

translated_l = []

for line in translated:
    translated_l.append(line)

for number in list:
    inp = input(f"this is the russian sentence: \n {translated_l[number]}")
    if inp == "S" or inp == "n" or inp == "s" or inp == "stop" or inp == "N":
        break
    inp = input(f"this is the english sentence: \n {parsed_l[number]}")
    if inp == "S" or inp == "n" or inp == "s" or inp == "stop" or inp == "N":
        break

parsed.close()
translated.close()
