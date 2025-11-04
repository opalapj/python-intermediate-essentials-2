from os import strerror


try:
    s = open("data/4_3_1_2.txt", "rt")
except IOError as e:
    print("I/O error occurred: ", strerror(e.errno))
else:
    ccnt = lcnt = slcnt = 0
    lines = s.readlines(20)
    while len(lines) != 0:
        for line in lines:
            lcnt += 1
            for ch in line:
                slcnt += 1
                ccnt += 1
                if ch != "\n":
                    print(ch, end="")
            print("     ", slcnt)
            slcnt = 0
        lines = s.readlines(10)
    s.close()
    print("\nCharacters in file:", ccnt)
    print("Lines in file:     ", lcnt)
