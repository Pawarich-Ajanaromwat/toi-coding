number = input()
digit1 = int(number[0])
digit2 = int(number[1])
digit3 = int(number[2])
digit4 = int(number[3])
digit5 = int(number[4])

code = ""
if digit1 > 5:
    code += "9"
elif digit2 > 5:
    code += "10"
elif digit3 > 5:
    code += "11"
elif digit4 > 5:
    code += "12"
elif digit5 > 5:
    code += "14"
else:
    code += "13"
    
#Palindrome check
if digit1 == digit5 and digit2 == digit4:
    if digit1 + digit5 > 5:
        code += "1"
    elif digit2 * digit4 > 5:
        code += "2"
else:
    if digit1 // digit5 >5:
        code += "1"
    elif digit2 - digit5 >5:
        code += "2"
    else:
        code += "0"
        
if (digit1 + digit2 + digit3 + digit4 + digit5) > 25:
    code += "1"
elif (digit1 * digit2 * digit3 * digit4 * digit5) > 55:
    code += "2"
else:
    code += "0"
    
print(code)