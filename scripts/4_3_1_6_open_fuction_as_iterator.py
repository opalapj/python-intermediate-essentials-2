from os import strerror


try:
    s = open("data/4_3_1_2.txt", "rt")
except IOError as e:
    print("I/O error occurred: ", strerror(e.errno))
else:
    ccnt = lcnt = 0
    for line in s:
        lcnt += 1
        for ch in line:
            print(ch, end="")
            ccnt += 1
    print("\nCharacters in file:", ccnt)
    print("Lines in file:     ", lcnt)
