def read_int(prompt, mmin, mmax):
    try:
        nmbr = int(input(prompt))
        if mmin <= nmbr <= mmax:
            return nmbr
        else:
            print('Error: the value is not within permitted range (' + str(mmin) + '..' + str(mmax) + ')')
            return read_int(prompt, mmin, mmax)
    except ValueError:
        print('Error: wrong input')
        return read_int(prompt, mmin, mmax)


v = read_int("Enter a number from -10 to 10: ", -10, 10)
print("The number is:", v)
