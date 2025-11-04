from random import randint
from random import seed


seed()
list1 = [randint(-10, 10) for x in range(5)]  # creating input for filter function
print(list1)

gen = filter(
    lambda x: x > 0 and x % 2 == 0, list1
)  # creating generator using filter function
list2 = list(gen)  # using generator to create a list
print(list2)

for g in gen:  # once used, generator cannot be used again, for example, for a for loop
    print(g)  # failed attempt

# gen = filter(lambda x: x > 0 and x % 2 == 0, list1)  # generator must be re-created...
# for g in gen:
#     print(g)
