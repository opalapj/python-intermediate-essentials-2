class I:
    def __init__(self):
        print("init")
        self.s = "abc"
        self.i = 0

    def __iter__(self):
        print("iter")
        return self

    def __next__(self):
        print("next")
        if self.i == len(self.s):
            raise StopIteration
        v = self.s[self.i]
        self.i += 1
        return v


for x in I():
    print(x)
