text = input('Enter some text: \n')
text = text.replace(' ', '').upper()

if text == '':
    print('It\'s not a palindrome')
else:
    for i in range(len(text) // 2):
        if text[i] != text[-1 - i]:
            print('It\'s not a palindrome')
            break
    else:
        print('It is a palindrome')
