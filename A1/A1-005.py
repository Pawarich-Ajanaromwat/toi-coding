month = int(input())
day = int(input())

if month ==1 or month ==2 or month ==3:
    if month ==3 and day >=21:
        season = "spring"
    else:
        season = "winter"

if month ==4 or month ==5 or month ==6:
    if month ==6 and day >=21:
        season = "summer"
    else:
        season = "spring"

if month ==7 or month ==8 or month ==9:
    if month ==9 and day >=21:
        season = "fall"
    else:
        season = "summer"

if month ==10 or month ==11 or month ==12:
    if month ==12 and day >=21:
        season = "winter"
    else:
        season = "fall"

print(season)