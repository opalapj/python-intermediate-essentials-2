class WeekDayError(Exception):
    pass


class Weeker:
    weekdays = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

    def __init__(self, day):
        if day in self.weekdays:
            self.day_name = day
        else:
            raise WeekDayError()

    def __str__(self):
        return self.day_name

    def add_days(self, n):
        self.day_name = new_day_indicator(self.day_name, n)

    def subtract_days(self, n):
        n = -n
        self.day_name = new_day_indicator(self.day_name, n)


def new_day_indicator(present_day, switch):
    present_day_idx = Weeker.weekdays.index(present_day)
    new_day_idx_temp = present_day_idx + switch
    new_day_idx = new_day_idx_temp % 7
    new_day = Weeker.weekdays[new_day_idx]
    return new_day


try:
    weekday = Weeker("Mon")
    print(weekday)
    weekday.add_days(15)
    print(weekday)
    weekday.subtract_days(23)
    print(weekday)
    weekday = Weeker("Monday")
except WeekDayError:
    print("Sorry, I can't serve your request.")
