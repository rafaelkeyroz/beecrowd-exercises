code, qnt = input().split()
code, qnt = int(code), int(qnt)

hot_dog = 4.00
xsalad = 4.50
xbacon = 5.00
toast = 2.00
soda = 1.50

if code == 1:
    hot_dog = hot_dog * qnt
    print(f"Total: R$ {hot_dog:.2f}")
elif code == 2:
    xsalad = xsalad * qnt
    print(f"Total: R$ {xsalad:.2f}")
elif code == 3:
    xbacon = xbacon * qnt
    print(f"Total: R$ {xbacon:.2f}")
elif code == 4:
    toast = toast * qnt
    print(f"Total: R$ {toast:.2f}")
elif code == 5:
    soda = soda * qnt
    print(f"Total: R$ {soda:.2f}")


