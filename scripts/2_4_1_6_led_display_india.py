ptrns = [
    '1111110',
    '0110000',
    '1101101',
    '1111001',
    '0110011',
    '1011011',
    '1011111',
    '1110000',
    '1111111',
    '1111011'
]


def print_number(n):
    strng = str(n)  # (n)umber to string
    rows_strng = ['' for _ in range(5)]  # rows for string
    for chrt in strng:
        rows_chrt = [[' ', ' ', ' '] for _ in range(5)]
        ptrn = ptrns[int(chrt)]
        if ptrn[0] == '1':
            rows_chrt[0][0] = rows_chrt[0][1] = rows_chrt[0][2] = '*'
        if ptrn[1] == '1':
            rows_chrt[0][2] = rows_chrt[1][2] = rows_chrt[2][2] = '*'
        if ptrn[2] == '1':
            rows_chrt[2][2] = rows_chrt[3][2] = rows_chrt[4][2] = '*'
        if ptrn[3] == '1':
            rows_chrt[4][0] = rows_chrt[4][1] = rows_chrt[4][2] = '*'
        if ptrn[4] == '1':
            rows_chrt[2][0] = rows_chrt[3][0] = rows_chrt[4][0] = '*'
        if ptrn[5] == '1':
            rows_chrt[0][0] = rows_chrt[1][0] = rows_chrt[2][0] = '*'
        if ptrn[6] == '1':
            rows_chrt[2][0] = rows_chrt[2][1] = rows_chrt[2][2] = '*'
        for row in range(5):
            rows_strng[row] += ''.join(rows_chrt[row]) + ' '
    for row in rows_strng:
        print(row)


while True:
    while True:
        try:
            number = int(input('Enter a non-negative integer number: '))
            break
        except ValueError:
            print('Wrong number!')
    if number >= 0:
        break
    else:
        print('Wrong number!')

print_number(number)
