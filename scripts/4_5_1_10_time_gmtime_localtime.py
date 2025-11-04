import time


timestamp = 1572879180
t_utc = time.gmtime(timestamp)
print(t_utc)
print(type(t_utc).__name__)

t_local = time.localtime(timestamp)
print(t_local)
print(type(t_local).__name__)

t_asc = time.asctime(t_utc)
print(t_asc)
print(type(t_asc).__name__)

t_gm = time.mktime((2019, 11, 4, 14, 53, 0, 0, 308, 0))
print(t_gm)
print(type(t_gm).__name__)
