from datetime import date
from datetime import datetime


d1 = date(2020, 11, 4)
d2 = date(2019, 11, 4)
date_delta = d1 - d2
date_delta_rev = d2 - d1
print(date_delta)
print(type(date_delta).__name__)
print(date_delta_rev)
print(type(date_delta_rev).__name__)

dt1 = datetime(2019, 11, 4, 0, 0, 0)
dt2 = datetime(2019, 11, 4, 14, 53, 0)
datetime_delta = dt1 - dt2
datetime_delta_rev = dt2 - dt1
print(datetime_delta)
print(type(datetime_delta).__name__)
print(datetime_delta_rev)
print(type(datetime_delta_rev).__name__)
