a, b, c = input().split()
a, b, c = float(a), float(b), float(c)

delta = (b ** 2) - 4 * (a * c)

if a == 0:
    print("Impossivel calcular")
elif delta < 0:
    print("Impossivel calcular")
else:
    R1 = ((-b) + (delta ** 0.5))/(2 * a)
    R2 = ((-b) - (delta ** 0.5))/(2 * a)
    print(f"R1 = {R1:.5f}")
    print(f"R2 = {R2:.5f}")

