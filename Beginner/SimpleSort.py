a, b, c = input().split()
a, b, c = int(a), int(b), int(c)
menor = a
maior = a
soma = a + b + c

if b < menor:
    menor = b
if c < menor:
    menor = c
if b > maior:
    maior = b
if c > maior:
    maior = c

meio = soma - menor - maior


print(menor)
print(meio)
print(maior)
print()
print(a)
print(b)
print(c)





