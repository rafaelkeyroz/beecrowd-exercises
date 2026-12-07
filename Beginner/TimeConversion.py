time_sec = int(input())

hour = time_sec // 3600
hourRest = time_sec % 3600
minute = hourRest // 60
minuteRest = hourRest % 60
sec = minuteRest

print(f"{hour}:{minute}:{sec}")