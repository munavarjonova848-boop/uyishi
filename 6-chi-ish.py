num = input("Telfon raqamingizni kiriting: ")

if len(num) == 13 and num.startswith("+998") and num.isdigit:
    print("Telfon raqam to'g'ri")
else:
    print("Telfon raqam xato")