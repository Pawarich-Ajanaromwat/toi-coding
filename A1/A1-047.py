count = int(input())
time = int(input())

total_time = count * time
hours = total_time // 60
minutes = total_time % 60

if minutes == 0:
    print(f"{hours} hours")
else:
    print(f"{hours} hours {minutes} minutes")