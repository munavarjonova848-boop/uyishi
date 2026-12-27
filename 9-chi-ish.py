a = float(input("1-chi tomoni kiriting: "))
b = float(input("2-chi tomoni kiriting: "))
c = float(input("3-chi tomoni kiriting: "))

if a + b > c and a + c > b and b + c > a:
    print("Uchburchak hosil qilish mumkin!")
else:
    print("Uchburchak hosil qilib bo'lmaydi!")