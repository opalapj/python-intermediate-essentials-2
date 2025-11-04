list_1 = [x for x in range(5)]  # creating input for map function
print(list_1)

gen = map(lambda x: 2**x, list_1)  # creating generator using map function
list_2 = list(gen)  # using generator to create a list
print(list_2)

for g in gen:  # once used, generator cannot be used again, for example, for a for loop
    print(g)  # failed attempt

# gen = map(lambda x: 2 ** x, list_1)  # generator must be re-created...
# for g in gen:
#     print(g)

for g in map(lambda x: 2**x, list_1):  # ... or invoked directly in for loop
    print(g)

for x in map(
    lambda x: x * x, list_2
):  # using previously generated list as input to next map function
    print(x, end=" ")
