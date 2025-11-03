class ExampleClass:
    varia = 1

    def __init__(self, val):
        ExampleClass.varia = val  # class variable
        self.varia = val  # instance variable
        varia = val  # local variable  # noqa


print(ExampleClass.__dict__)

example_object = ExampleClass(2)

print(ExampleClass.__dict__)
print(example_object.__dict__)
