class A:
    def __init__(self, v=2):
        print("init")
        self.v = v

    def set(self, v=1):
        print("set")
        self.v += v
        return self.v


a = A()
b = a
b.set()
print(a.v)
