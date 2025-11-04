from os import strerror


try:
    fo = open("data/4_3_1_7.txt", "wt")
    for i in range(10):
        s = "line #" + str(i + 1) + "\n"
        # fo.write(s)
        for ch in s:
            fo.write(ch)
    fo.close()
except IOError as e:
    print("I/O error occurred: ", strerror(e.errno))
