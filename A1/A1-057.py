guess_number = int(input())
random_number = int(input())

if guess_number <= 0 or guess_number > 6 or random_number <= 0 or random_number > 6:
    print("Invalid")
elif guess_number == random_number:
    print("Correct!")
else:
    print("Wrong!")