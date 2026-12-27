age = int(input("Yoshingizni kiriting: "))
week = input("Hafta kunini kiriting: ")

if age <= 0:
    print("Xato yosh")
elif age <= 6:
    narx = 0
elif age <= 17:
    narx = 15000
elif age <= 25:
    narx = 25000
elif age <= 60:
    narx = 35000
else:
    narx = 20000

if age > 0:
    if week == "yakshanba":
        chegirma = narx / 100 * 20
        narx = narx - chegirma

    if narx == 0:
        print("Bepul")
    else:
        print("Chipta narxi:", narx, "so'm")