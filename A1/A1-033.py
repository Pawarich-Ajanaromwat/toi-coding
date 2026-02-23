number = int(input())

input_list = []
for i in range(number):
    input_list.append(input())

count = 0
for item in input_list:
    if item in "aeiouAEIOU":
        count += 1
        
print(count)