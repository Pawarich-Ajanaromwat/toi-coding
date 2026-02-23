text = input()

result = ""
count = 1

for i in range(len(text)-1):
    if text[i] == text[i+1]:
        count += 1
    else:
        result += str(count) + text[i]
        count = 1

result += str(count) + text[-1]

print(result)