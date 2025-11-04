from datetime import datetime


dt = datetime(year=2020, month=11, day=4, hour=14, minute=53)
print(dt)
print(type(dt).__name__, "\n")
print(dt.strftime("%Y/%m/%d %H:%M:%S"))
print(dt.strftime("%y/%B/%d %H:%M:%S %p"))
print(dt.strftime("%a, %Y %b %d"))
print(dt.strftime("%A, %Y %B %d"))
print("Weekday:", dt.strftime("%w"))
print("Day of the year:", dt.strftime("%j"))
print("Week number of the year:", dt.strftime("%U"))
