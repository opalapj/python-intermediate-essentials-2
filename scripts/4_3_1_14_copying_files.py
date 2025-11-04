from os import strerror


srcname = "data/4_3_1_2.txt"
try:
    src = open(srcname, "rb")
except IOError as e:
    print("Cannot open the source file: ", strerror(e.errno))
    exit(e.errno)

dstname = "data/4_3_1_2_copy.txt"
try:
    dst = open(dstname, "wb")
except Exception as e:
    print("Cannot create the destination file: ", strerror(e.errno))
    src.close()
    exit(e.errno)

buffer = bytearray(50)
total = 0
try:
    readin = src.readinto(buffer)
    while readin > 0:
        written = dst.write(buffer[:readin])
        total += written
        readin = src.readinto(buffer)
except IOError as e:
    print("Cannot create the destination file: ", strerror(e.errno))
    exit(e.errno)

print(total, "byte(s) successfully written")
src.close()
dst.close()
