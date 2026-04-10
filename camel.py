word=input("Camelcase: ")
snake=""
for letter in word:
    if letter.isupper():
        snake+="_"+letter.lower()
    else:
        snake+=letter
print("snakecase:",snake)
