username = input("Username kiriting: ")

if len(username) < 3:
    print("Username juda qisqa")
elif len(username) >= 3 and len(username) <= 8:
    print("Username qabul qilindi")
elif len(username) > 8:
    print("Username juda uzun")