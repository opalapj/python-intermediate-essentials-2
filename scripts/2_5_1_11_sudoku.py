# ---sample---
# rows = [
#     '295743861',
#     '431865927',
#     '876192543',
#     '387459216',
#     '612387495',
#     '549216738',
#     '763524189',
#     '928671354',
#     '154938672'
# ]
# ---
# ---user input---
rows = []
for i in range(9):
    message = 'Enter ' + str(i + 1) + ' row (9 digits): '
    while True:
        row = input(message)
        if row.isdigit() and len(row) == 9:
            rows.append(row)
            break
        else:
            print('Invalid row. Try again.')
# ---
print()
for i in range(len(rows)):
    print(''.join(rows[i]))
print()
while True:
    check = 0
    check_correct = 0
    start_row = 0
    while check == check_correct and check < 9:
        row = rows[start_row]
        check += 1
        row = list(row)
        row.sort()
        for element in range(len(row)):
            if element + 1 != int(row[element]):
                print('Row', check, 'incorrect.')
                break
        else:
            check_correct += 1
            print('Row', check, 'correct.')
            start_row += 1
    if check != check_correct:
        break
    print()
    check = 0
    check_correct = 0
    start_column = 0
    while check == check_correct and check < 9:
        column = ''
        for i in range(len(rows)):
            column += rows[i][start_column]
        check += 1
        column = list(column)
        column.sort()
        for element in range(len(column)):
            if element + 1 != int(column[element]):
                print('Column', check, 'incorrect.')
                break
        else:
            check_correct += 1
            print('Column', check, 'correct.')
            start_column += 1
    if check != check_correct:
        break
    print()
    check = 0
    check_correct = 0
    start_row = 0
    start_column = 0
    while check == check_correct and check < 9:
        sub_square = ''
        elements = 0
        for i in range(start_row, start_row + 3):
            for j in range(start_column, start_column + 3):
                sub_square += rows[i][j]
                elements += 1
                if elements % 9 == 0:
                    check += 1
                    sub_square = list(sub_square)
                    sub_square.sort()
                    for element in range(len(sub_square)):
                        if element + 1 != int(sub_square[element]):
                            print('Sub-square', check, 'incorrect.')
                            break
                    else:
                        check_correct += 1
                        print('Sub-square', check, 'correct.')
                        start_column += 3
                        if check % 3 == 0:
                            start_column = 0
                            start_row += 3
    if check != check_correct:
        break
    print()
    print('Great job Karo!')
    break
