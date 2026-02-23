def mixColor(c1,c2):
    result = (c1+c2)/2
    return result

color1 = input().split()
color2 = input().split()

R1 = int(color1[0])
G1 = int(color1[1])
B1 = int(color1[2])

R2 = int(color2[0])
G2 = int(color2[1])
B2 = int(color2[2])

R3 = mixColor(R1,R2)
G3 = mixColor(G1,G2)
B3 = mixColor(B1,B2)

print(f"{int(R3)} {int(G3)} {int(B3)}")
