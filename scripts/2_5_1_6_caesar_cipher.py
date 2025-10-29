def coder(message, shifter):
    cipher = ''
    for char in message:
        if char.isalpha():
            code = ord(char) + shifter
            if char.isupper():
                if code > ord('Z'):
                    code -= 26
            else:
                if code > ord('z'):
                    code -= 26
            cipher += chr(code)
        else:
            cipher += char
    return print(cipher)


msg = input("Enter your message: ")

while True:
    while True:
        try:
            sftr = int(input("Enter your shifter (integer number from range 1...25): "))
            break
        except ValueError:
            print('Wrong number!')
    if sftr in range(1, 26):
        break
    else:
        print('Wrong number!')

coder(msg, sftr)
