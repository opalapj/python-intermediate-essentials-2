from datetime import datetime


dt = datetime(2019, 11, 4, 14, 53)
date = dt.date()
time = dt.time()

print("Datetime:", dt)
print(type(dt).__name__)
print("Date:", date)
print(type(date).__name__)
print("Time:", time)
print(type(time).__name__)
