temporary_values = "1h 45m,360s,25m,30m 120s,2h 60s"

total_minutes = 0

space_separated = temporary_values.replace(",", " ")
values_list = space_separated.split()


for value in values_list:
    unit = value[-1]
    value_without_units = int(value[:-1])
    if unit == "h":
        total_minutes += value_without_units * 60
    elif unit == "m":
        total_minutes += value_without_units
    elif unit == "s":
        total_minutes += value_without_units // 60

print("Общее время в минутах:", total_minutes)