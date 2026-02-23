text = input().split()

pencil = int(text[0])
book = int(text[1])
color_box = int(text[2])

pencil_price = 25
book_price = 40
color_box_price = 55

total = (pencil * pencil_price) + (book * book_price) + (color_box * color_box_price)

if pencil + book + color_box >= 3:
    total = total * 0.9

print(int(total))