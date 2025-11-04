import calendar as cal


class MyCalendar(cal.Calendar):
    def __init__(self):
        super().__init__()
        self.count = None

    def count_weekday_in_year(self, year, weekday):
        self.count = 0
        for m in range(1, 13):
            month = self.monthdays2calendar(year, m)
            for week in month:
                for day in week:
                    md, wd = day
                    if md != 0 and wd == weekday:
                        self.count += 1
        return self.count


c = MyCalendar()
days_in_year = 0
for i in range(7):
    result = c.count_weekday_in_year(2000, i)
    print(i, "->", result)
    days_in_year += result
print("Total number of days:", days_in_year)
