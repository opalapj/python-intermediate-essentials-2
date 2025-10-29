def converter(text):
    text = text.replace(' ', '').upper()
    text = list(text)
    text.sort()
    return text


text1 = input('Enter first text: ')
text1 = converter(text1)
text2 = input('Enter second text: ')
text2 = converter(text2)

if text1 == text2 and text1 != []:
    print('Anagrams')
else:
    print('Not anagrams')
