import errno
from os import strerror


print(errno.ENOENT)

try:
    s = open("test.txt", "rt")
    # Actual processing goes here.
    s.close()
except BaseException as exception:
    print("Name of exception:", type(exception).__name__)
    print("Error number:", exception.errno)
    print("Error description:", strerror(exception.errno))
