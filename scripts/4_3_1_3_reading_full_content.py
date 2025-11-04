from os import strerror


try:
    s = open("data/4_3_1_2.txt", "rt")
except IOError as e:
    print("I/O error occurred: ", strerror(e.errno))
else:
    cnt = 0
    content = s.read()
    for ch in content:
        print(ch, end="")
        cnt += 1
    s.close()
    print("\nCharacters in file:", cnt)
