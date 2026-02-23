temperature = int(input())
unit = input().lower()

if unit == "c":
    if temperature <= 0:
        print("solid")
    elif temperature >= 100:
        print("gas")
    else:
        print("liquid")
elif unit == "f":
    if temperature <= 32:
        print("solid")
    elif temperature >= 212:
        print("gas")
    else:
        print("liquid")
else:
    print("invalid unit")

