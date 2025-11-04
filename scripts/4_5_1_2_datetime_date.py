import time
from datetime import date


today = date.today()

print("Today:", today)
print("Year:", today.year)
print("Month:", today.month)
print("Day:", today.day)

my_date = date(1994, 9, 22)
print("My birthday:", my_date)

timestamp = time.time()
print("Timestamp:", timestamp)
d = date.fromtimestamp(timestamp)
print("Date:", d)

date_string = "2019-11-04"
d = date.fromisoformat(date_string)
print("Date string:", date_string, "type long:", type(date_string))
print("Date string:", date_string, "type short:", type(date_string).__name__)
print("Date from string:", d, "type long:", type(d))
print("Date from string:", d, "type short:", type(d).__name__)
d = date(1991, 2, 5)
print(d)

d = d.replace(year=1992, month=1, day=16)
print(d)

print(d.weekday())
print(d.isoweekday())
