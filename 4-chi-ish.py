email = input("Emailingizni kiriting: ")

xato = "Email noto'g'ri"
if not email.strip():
    print(xato)
elif not (email.strip() == email):
    print(xato)
elif not (email.find(" ") == -1):
    print(xato)
elif not (email.count("@") == 1):
    print(xato)
elif not email.endswith((".com", ".uz")):
    print(xato)
else:
    a_index = email.find("@")
    if a_index > 0 and email.find(".", a_index + 1) > a_index + 1:
        print("Email to'g'ri")
    else:
        print(xato)