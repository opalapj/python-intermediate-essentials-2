import calendar


c = calendar.Calendar()
print(c)
print(c.monthdayscalendar(2023, 6))
print(type(c).__name__)
print(calendar.MONDAY)

t = calendar.TextCalendar()
print(t.formatmonth(2023, 5))
print(t.formatmonth(2023, 5, 4))
print(t.formatmonth(2023, 5, l=2))

cc = calendar.calendar(2023)
print(cc)
calendar.prcal(2023)

print(calendar.weekheader(2))
print(calendar.weekheader(3))
