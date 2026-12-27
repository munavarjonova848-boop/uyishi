yosh = int(input("Yoshingizni kiriting: "))

if yosh > 0 and yosh <= 6:
    print("Bog'cha yoshida")
elif yosh >= 7 and yosh <= 17:
    print("Maktab o'quvchisi")
elif yosh >= 18 and yosh <= 23:
    print("Talaba")
elif yosh >= 24 and yosh <= 60:
    print("Ishchi")
elif yosh >= 61 and yosh <= 101:
    print("Nafaqaxo'r")
else:
    print("Noto'g'ri yosh kiritildi")