class Timer:
    def __init__(self, h=0, m=0, s=0):
        self.__hour = h
        self.__minute = m
        self.__second = s
        self.__time_string = format_time_string(
            self.__hour, self.__minute, self.__second
        )

    def __str__(self):
        return self.__time_string

    def next_second(self):
        self.__second += 1
        self.__time_string = format_time_string(
            self.__hour, self.__minute, self.__second
        )

    def prev_second(self):
        self.__second -= 1
        self.__time_string = format_time_string(
            self.__hour, self.__minute, self.__second
        )


def format_time_string(h, m, s):
    second_temp = s
    minute_add, second_final = second_temp // 60, second_temp % 60
    minute_temp = m + minute_add
    hour_add, minute_final = minute_temp // 60, minute_temp % 60
    hour_temp = h + hour_add
    hour_final = hour_temp % 24
    hour = str(hour_final).zfill(2)
    minute = str(minute_final).zfill(2)
    second = str(second_final).zfill(2)
    time_string = ":".join([hour, minute, second])
    return time_string


timer = Timer(23, 59, 59)
print(timer.__dict__)
print(Timer.__dict__)
print(timer)
timer.next_second()
print(timer)
timer.prev_second()
print(timer)
