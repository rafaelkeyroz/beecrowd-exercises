value = int(input())
hundred = value // 100
hundredRest = value % 100
fifty = hundredRest // 50
fiftyRest = hundredRest % 50
twenty = fiftyRest // 20
twentyRest = fiftyRest % 20
ten = twentyRest // 10
tenRest = twentyRest % 10
five = tenRest // 5
fiveRest = tenRest % 5
two = fiveRest // 2
twoRest = fiveRest % 2
one = twoRest // 1

print(f"{value}")
print(f"{hundred} nota(s) de R$ 100,00")
print(f"{fifty} nota(s) de R$ 50,00")
print(f"{twenty} nota(s) de R$ 20,00")
print(f"{ten} nota(s) de R$ 10,00")
print(f"{five} nota(s) de R$ 5,00")
print(f"{two} nota(s) de R$ 2,00")
print(f"{one} nota(s) de R$ 1,00")

