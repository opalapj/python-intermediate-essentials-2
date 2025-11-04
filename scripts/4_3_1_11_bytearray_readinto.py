from os import strerror


data_w = bytearray(10)

for i in range(len(data_w)):
    data_w[i] = 10 + i
    # data_w[i] = 97 + i  # For more readable data (e.g. for open with notepad and decoding with utf-8).

try:
    bf = open("data/file.bin", "wb")
except IOError as e:
    print("I/O error occurred:", strerror(e.errno))
else:
    bf.write(data_w)
    bf.close()

data_r = bytearray(10)

try:
    bf = open("data/file.bin", "rb")
except IOError as e:
    print("I/O error occurred:", strerror(e.errno))
else:
    bf.readinto(data_r)
    bf.close()

for b in data_r:
    print(hex(b), end=" ")
