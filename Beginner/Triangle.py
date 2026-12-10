a, b, c = input().split()
a, b, c = float(a), float(b), float(c)

maior = a

if maior < b:
    maior = b
if maior < c:
    maior = c

somaTotal = a + b + c
somaMenores = somaTotal - maior

if somaMenores > maior:
    print(f"Perimetro = {somaTotal}")
else:
    areaTrapezio = ((a + b)* c)/2
    print(f"Area = {areaTrapezio}")   








