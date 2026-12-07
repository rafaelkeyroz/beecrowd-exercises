valor = float(input())
centavos = int(round(valor * 100))

cem = centavos // 10000
resto = centavos % 10000
cinq = resto // 5000
resto = resto % 5000
vinte = resto // 2000
resto = resto % 2000
dez = resto // 1000
resto = resto % 1000
cinco = resto // 500
resto = resto % 500
dois = resto // 200
resto = resto % 200
um = resto // 100
resto = resto % 100
cinqCent = resto // 50
resto = resto % 50
vintCincoCent = resto // 25
resto = resto % 25
dezCent = resto // 10
resto = resto % 10
cincoCent = resto // 5
resto = resto % 5
umCent = resto // 1

print("NOTAS:")
print(f"{cem} nota(s) de R$ 100.00")
print(f"{cinq} nota(s) de R$ 50.00")
print(f"{vinte} nota(s) de R$ 20.00")
print(f"{dez} nota(s) de R$ 10.00")
print(f"{cinco} nota(s) de R$ 5.00")
print(f"{dois} nota(s) de R$ 2.00")
print("MOEDAS:")
print(f"{um} moeda(s) de R$ 1.00")
print(f"{cinqCent} moeda(s) de R$ 0.50")
print(f"{vintCincoCent} moeda(s) de R$ 0.25")
print(f"{dezCent} moeda(s) de R$ 0.10")
print(f"{cincoCent} moeda(s) de R$ 0.05")
print(f"{umCent} moeda(s) de R$ 0.01")
