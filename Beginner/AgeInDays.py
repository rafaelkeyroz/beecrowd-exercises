days = int(input())

year = days // 365
yearRest = days % 365
months = yearRest // 30
monthsRest = yearRest % 30
day = monthsRest 
print(f"{year} ano(s)")
print(f"{months} mes(es)")
print(f"{day} dia(s)")

