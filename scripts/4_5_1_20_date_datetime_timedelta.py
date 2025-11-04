from datetime import date
from datetime import datetime
from datetime import timedelta


delta = timedelta(weeks=2, days=2, hours=3)
print("Delta:", delta)
print("Days:", delta.days)
print("Seconds:", delta.seconds)
print("Microseconds:", delta.microseconds)

delta2 = delta * 2
print(delta2)

d = date(2019, 10, 4) + delta2
print(d)

dt = datetime(2019, 10, 4, 14, 53) + delta2
print(dt)
