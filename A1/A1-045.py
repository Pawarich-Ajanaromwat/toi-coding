distance = float(input())

cost = 0

# first 1 km 35 baht
cost += 35
distance -= 1

# next 1-10 km 5 baht per km
if distance > 0:
    if distance <= 9:
        cost += distance * 5
        distance = 0
    else:
        cost += 9 * 5
        distance -= 9

# beyond 10 km 8 baht per km
if distance > 0:
    cost += distance * 8
print(int(cost))