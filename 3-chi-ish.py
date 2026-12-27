username = input("User name kiriting: ")
password = input("Parol kiriting: ")

if not username.strip() or not password.strip():
    print("Username yoki parol bo'sh bo'lishi mumkun emas!!")
elif username == "admin" and password == "admin123":
    print("Admin paneliga xush kelibsiz!")
elif username == "student" and password == "12345":
    print("O'quvchi kabinetiga xush kelibsiz!")
else:
    print("Login yoki parol noto'g'ri!")