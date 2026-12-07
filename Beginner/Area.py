a, b, c = input().split()
a, b, c = float(a), float(b), float(c)
pi = 3.14159
triangle = (a * c)/2
circleRadius = pi * (c*c)
trap = ((a + b) * c)/2
square = b * b
rectangle = a * b
print(f"TRIANGULO: {triangle:.3f}")
print(f"CIRCULO: {circleRadius:.3f}")
print(f"TRAPEZIO: {trap:.3f}")
print(f"QUADRADO: {square:.3f}")
print(f"RETANGULO: {rectangle:.3f}")