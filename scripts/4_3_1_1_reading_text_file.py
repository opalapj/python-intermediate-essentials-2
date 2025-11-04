# Opening .txt in read mode, returning it as a file object:
stream1 = open("data/4_3_1_1.txt", "rt", encoding="utf-8")
stream2 = open("data/4_3_1_1.txt", "rt")

print("File content with encoding:")
print(stream1.read())  # printing the content of the file
print()
print("File content without encoding:")
print(stream2.read())  # printing the content of the file
