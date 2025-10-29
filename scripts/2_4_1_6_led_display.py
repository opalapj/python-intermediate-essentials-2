zero = [
    '***',
    '* *',
    '* *',
    '* *',
    '***'
]

one = [
    '  *',
    '  *',
    '  *',
    '  *',
    '  *'
]

two = [
    '***',
    '  *',
    '***',
    '*  ',
    '***'
]

three = [
    '***',
    '  *',
    '***',
    '  *',
    '***'
]

four = [
    '* *',
    '* *',
    '***',
    '  *',
    '  *'
]

five = [
    '***',
    '*  ',
    '***',
    '  *',
    '***'
]

six = [
    '***',
    '*  ',
    '***',
    '* *',
    '***'
]

seven = [
    '***',
    '  *',
    '  *',
    '  *',
    '  *'
]

eight = [
    '***',
    '* *',
    '***',
    '* *',
    '***'
]

nine = [
    '***',
    '* *',
    '***',
    '  *',
    '***'
]

while True:
    while True:
        try:
            digit = int(input('Enter a non-negative integer number: '))
            break
        except ValueError:
            print('Wrong number!')
    if digit >= 0:
        break
    else:
        print('Wrong number!')

digit_strng = str(digit)

for i in range(5):
    for d in digit_strng:
        if d == '0':
            print(zero[i], end=' ')
        elif d == '1':
            print(one[i], end=' ')
        elif d == '2':
            print(two[i], end=' ')
        elif d == '3':
            print(three[i], end=' ')
        elif d == '4':
            print(four[i], end=' ')
        elif d == '5':
            print(five[i], end=' ')
        elif d == '6':
            print(six[i], end=' ')
        elif d == '7':
            print(seven[i], end=' ')
        elif d == '8':
            print(eight[i], end=' ')
        else:
            print(nine[i], end=' ')
    print()
