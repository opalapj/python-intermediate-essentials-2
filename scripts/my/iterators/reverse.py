class Reverse:
    """Iterator for looping over a sequence backwards."""

    def __init__(self, data):
        print("__init__")
        self.data = data
        self.index = len(data)

    def __iter__(self):
        print("__iter__")
        return self

    def __next__(self):
        print("__next__")
        if self.index == 0:
            raise StopIteration
        self.index = self.index - 1
        return self.data[self.index]


if __name__ == "__main__":
    for char in Reverse("spam"):
        print(char)
