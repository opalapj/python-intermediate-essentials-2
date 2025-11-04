class StudentsDataException(Exception):
    pass


class BadLine(StudentsDataException):
    def __init__(self, message, line_number):
        Exception.__init__(self, message)
        self.line_number = line_number


class FileEmpty(StudentsDataException):
    def __init__(self, message):
        Exception.__init__(self, message)


try:
    file_name = "data/4_3_1_17.txt"
    report = {}
    stream = open(file_name, "rt")
    notes = stream.read()
    stream.close()
    if notes:
        line_nmbr = 0
        for line in open(file_name, "rt"):
            line_nmbr += 1
            if len(line.split()) == 3:
                first_name, last_name, points = line.split()
                points = float(points)
                student = " ".join([first_name, last_name])
                if student in report:
                    report[student] += points
                else:
                    report[student] = points
            else:
                raise BadLine("Not enough data :(", line_nmbr)
    else:
        raise FileEmpty("File is empty :(")
    report_sorted = sorted(report.items(), key=lambda item: item[0])
    report = dict(report_sorted)
    for key, value in report.items():
        print(key.ljust(15, " "), value)
except FileEmpty as exc:
    print(exc)
except FileNotFoundError as exc:
    print(exc)
except BadLine as exc:
    print(exc)
    print("Infected line:", exc.line_number)
except BaseException as exc:  # part for unidentified exceptions
    print("Name of exception:", type(exc).__name__)
else:
    print("Everything went fine")
finally:
    print("It's time to say goodbye")
