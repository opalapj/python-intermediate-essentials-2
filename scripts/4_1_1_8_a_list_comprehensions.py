# Simple list comprehension.
list_1 = []
for ex in range(6):
    list_1.append(10**ex)

list_2 = [10**ex for ex in range(6)]

print(list_1)
print(list_2)


# List comprehension with if statement.
the_list_3 = []
for x in range(10):
    if x % 2 == 0:
        the_list_3.append(1)

the_list_4 = [1 for x in range(10) if x % 2 == 0]

print(the_list_3)
print(the_list_4)


# List comprehension with if...else statement.
the_list_5 = []
for x in range(10):
    the_list_5.append(1 if x % 2 == 0 else 0)

the_list_6 = [1 if x % 2 == 0 else 0 for x in range(10)]

print(the_list_5)
print(the_list_6)
