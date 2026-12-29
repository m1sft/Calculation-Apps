
def add_time(start, duration, day=None):
    day_index = {"monday": 0, "tuesday": 1, "wednesday": 2, "thursday": 3, "friday": 4, "saturday": 5 ,"sunday": 6}
    day_array = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

    start_hour = start.split(":")[0]
    start_minute = (start.split(":")[1]).split(" ")[0]

    add_hour = duration.split(":")[0]
    add_minute = duration.split(":")[1]

    meridiem = start.split(" ")[1]
    am_pm = {"AM": "PM", "PM": "AM"}

    count_days = int(int(add_hour) / 24)

    hour = int(start_hour) + int(add_hour)
    minute = int(start_minute) + int(add_minute)
    if minute >= 60: 
        start_hour = int(start_hour) + 1
        minute = minute % 60

    count_meridiem_flips = int((int(start_hour) + int(add_hour)) / 12)
    hour = ((int(start_hour) + int(add_hour)) % 12)

    hour = hour = 12 if hour % 12 == 0 else hour
    if meridiem == "PM" and int(start_hour) + (int(add_hour) % 12) >= 12:
        count_days += 1

    hour = str(hour)
    minute = str(minute)

    if int(minute) < 10:
        minute = minute.zfill(2)

    meridiem = am_pm[meridiem] if count_meridiem_flips % 2 == 1 else meridiem

    time = hour + ":" + minute + " " + meridiem

    if day:
        day = day.lower()
        index = (day_index[day] + count_days) % 7
        new_day = day_array[index]
        time += ", " + new_day

    if count_days == 1:
        time += " " + "(next day)"
    elif count_days > 1:
        time += " (" + str(count_days) + " days later)"

    print(count_days)

    return time


print(add_time("11:59 PM", "24:05"))
