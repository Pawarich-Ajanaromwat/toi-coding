text = input()
number = int(input())

encrytext = ""
for i in range(len(text)):
    encrychar = chr(ord(text[i]) + number)
    if encrychar > 'z':
        encrychar = chr(ord(encrychar) - 26)
    encrytext += encrychar

print(encrytext)