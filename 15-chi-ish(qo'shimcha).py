parol = input("Parol kiriting: ")

if len(parol) < 4:
    print("Juda zaif parol")
elif len(parol) >= 4 and len(parol) <= 7:
    print("Zaif parol")
elif len(parol) >= 8 and len(parol) <= 12:
    print("O'rtacha parol")
elif len(parol) > 12:
    print("Kuchli parol")