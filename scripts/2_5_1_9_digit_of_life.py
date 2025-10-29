bday = input('Enter your birthday (in the format YYYYMMDD, or YYYYDDMM, or MMDDYYYY): ')

bday = list(bday)
while len(bday) > 1:
    digit_of_life = 0
    for digit in bday:
        digit_of_life += int(digit)
    bday = list(str(digit_of_life))

print(digit_of_life)
