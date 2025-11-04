from datetime import date
from datetime import datetime
from datetime import time


d = date(2020, 1, 4)
print(d.strftime("%Y/%m/%d--%A"))

t = time(14, 53)
print(t.strftime("%H:%M:%S"))

dt = datetime(2020, 11, 4, 14, 53)
print(dt.strftime("%y/%B/%d %H:%M:%S"))
