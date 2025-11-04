def fib(n):
    p = pp = 1
    for i in range(n):
        if i in [0, 1]:
            yield pp
        else:
            pp, p = pp + p, pp
            yield pp


generator = fib(10)
print(list(generator))
