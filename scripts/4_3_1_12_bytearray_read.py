from os import strerror


data_w = bytearray(10)

for i in range(len(data_w)):
    data_w[i] = 10 + i

try:
    bf = open("data/file.bin", "wb")
    bf.write(data_w)
    bf.close()
except IOError as e:
    print("I/O error occurred:", strerror(e.errno))

try:
    bf = open("data/file.bin", "rb")
    data_r = bytearray(
        bf.read()
    )  # Creating a bytearray by taking value directly from the bytes object.
    # data_r = bytearray(bf.read(5))
    bf.close()

    for b in data_r:
        print(hex(b), end=" ")

except IOError as e:
    print("I/O error occurred:", strerror(e.errno))
