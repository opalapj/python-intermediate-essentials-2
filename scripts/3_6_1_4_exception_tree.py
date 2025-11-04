def print_exception_tree(class_, nest=0):
    if nest > 1:
        print("   |" * (nest - 1), end="")
    if nest > 0:
        print("   +---", end="")

    print(class_.__name__)

    for subclass in class_.__subclasses__():
        print_exception_tree(subclass, nest + 1)


print_exception_tree(BaseException)
