def powers_of_2(
    n,
):  # such a function cannot be invoked in regular way - its only purpose is to be used as generator
    power = 1
    for j in range(n):
        yield power  # yield statement can be used only inside functions
        power *= 2


for v in powers_of_2(4):
    print(v)

t = [x for x in powers_of_2(4)]
print(t)

t = list(powers_of_2(4))
print(t)

for i in range(20):
    if i in powers_of_2(4):
        print(i)
