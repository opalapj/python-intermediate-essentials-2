import time


print(time.strftime("%Y/%m/%d %H:%M:%S"), "\n")
st = time.gmtime()
print(st)
print(time.strftime("%Y/%m/%d %H:%M:%S", st), "\n")

st = time.gmtime(0)
print(st)
print(time.strftime("%Y/%m/%d %H:%M:%S", st), "\n")

timestamp = 1572879180
st = time.gmtime(timestamp)
print(st)
print(time.strftime("%Y/%m/%d %H:%M:%S", st), "\n")
