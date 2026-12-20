people = int(input())
day1 = int(input())
day2 = int(input())

prev_day = day1
day = 0
days = 0

while people >= total:
    if day % 2 == 0:
        day3 = day1 * day2
        day1 = day3
        total = total + day1
        day += 1
        days += 1
    else:
        day -= 1
print(days)

# Optimized
people = int(input())
day1 = int(input())
day2 = int(input())

prev_day = day1
days = 0

while day1 <= people:
    day1 = prev_day + day1 * day2
    prev_day = day1 * day2
    days += 1
print(days)