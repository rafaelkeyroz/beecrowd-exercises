a, b = input().split()
a, b = int(a), int(b)
maior = a

if maior < b:
    maior = b

menor = (a + b) - maior

if maior%menor == 0:
    print("Sao Multiplos")
else:
    print("Nao sao Multiplos")