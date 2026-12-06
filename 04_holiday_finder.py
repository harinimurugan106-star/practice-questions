date = input()
day = int(date[:2])
month = int(date[3:])
days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
week = ["Thursday", "Friday", "Saturday", "Sunday", "Monday", "Tuesday", "Wednesday"]

if month < 1 or month > 12 or day < 1 or day > days[month - 1]:
    print("Invalid Date")
else:
    number = sum(days[:month - 1]) + day
    weekday = week[(number - 1) % 7]
    kind = "Holiday" if weekday in ("Saturday", "Sunday") else "Working"
    print(weekday, "Day", number, kind)
