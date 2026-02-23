card = input().upper()

card_value = {
    'A': 'ace', '2': 2, '3': 3, '4': 4, '5': 5,
    '6': 6, '7': 7, '8': 8, '9': 9, '10': 10,
    'J': 'jack', 'Q': 'queen', 'K': 'king'}

card_type = { 'D': 'diamonds', 'H': 'hearts', 'S': 'spades', 'C': 'clubs' }

card_1 = card[0:-1]
card_2 = card[-1]

print(f"{card_value[card_1]} of {card_type[card_2]}")