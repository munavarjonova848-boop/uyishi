word = input("So'z kiriting: ")

if word.isupper():
    print("So'z katta harflar bilan yozilgan")
else:
    print("So'z kichik yoki aralash harflar bilan yozilgan")

if len(word) < 3:
    print("Juda qisqa")
elif len(word) >= 3 and len(word) <= 5:
    print("Qisqa so'z")
elif len(word) >= 6 and len(word) <= 10:
    print("O'rtacha so'z")
elif len(word) > 10:
    print("Uzun so'z")