def i():
    s = "abcdef"
    for c in s[::2]:
        yield c


for x in i():
    print(x, end="")
