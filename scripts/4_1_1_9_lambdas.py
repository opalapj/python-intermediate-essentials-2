two = lambda: 2  # noqa: E731
sqr = lambda x: x * x  # noqa: E731
pwr = lambda x, y: x**y  # noqa: E731

for a in range(-2, 3):
    print(sqr(a), end=" ")
    print(pwr(a, two()))
