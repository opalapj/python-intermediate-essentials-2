from os import strerror


try:
    file_name = "data/4_3_1_2.txt"
    s = open(file_name, "rt")
    content = s.read()
    s.close()
    latin_letters = ""
    latin_letters_cntr = 0
    characters_cntr = 0
    for ch in content:
        print(ch, end="")
        characters_cntr += 1
        if ch.isalpha():
            latin_letters_cntr += 1
            latin_letters += ch.lower()
    print("\nCharacters in file:", characters_cntr)
    print("Latin letters in file:", latin_letters_cntr, "\n")
    cntr = {}
    for i in range(ord("a"), ord("z") + 1):
        c = latin_letters.count(chr(i))
        if c:
            cntr[chr(i)] = c
    cntr_sorted = sorted(cntr.items(), key=lambda item: item[1], reverse=True)
    cntr = dict(cntr_sorted)
    name, sep, ext = file_name.partition(".")
    fo = open(name + ".hist" + sep + ext, "wt")
    for latin_letter in cntr:
        line = latin_letter + " -> " + str(cntr[latin_letter])
        print(line)
        fo.write(line + "\n")
    fo.close()
except IOError as e:
    print("I/O error occurred:", strerror(e.errno))
