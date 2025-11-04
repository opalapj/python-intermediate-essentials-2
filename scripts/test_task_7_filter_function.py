numbers = [i * i for i in range(5)]
print(numbers)
foo = list(filter(lambda x: x % 2, numbers))
print(foo)
