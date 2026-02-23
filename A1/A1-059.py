origin_dest = input().split()
origin = origin_dest[0] 
dest = origin_dest[1]

weight = float(input())

cost = 0
if origin == "BKK" and dest == "CNX":
    cost = 10 + (weight * 30)
elif origin == "CNX" and dest == "UBP":
    cost = 15 + (weight * 40)
elif origin == "UBP" and dest == "BKK":
    cost = 20 + (weight * 40)
elif origin == "BKK" and dest == "PKT":
    cost = 25 + (weight * 50)
elif origin == "PKT" and dest == "CNX":
    cost = 30 + (weight * 60)
elif origin == "UBP" and dest == "PKT":
    cost = 40 + (weight * 70)
else:
    cost = 0

if cost.is_integer():
    cost = int(cost)

print(cost)