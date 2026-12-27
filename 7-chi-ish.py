age = input("Yoshingizni kiriting: ")
sum = int(input("Mahsulot narxini kiriting: "))

if age.isdigit:
    print("To'g'ri ma'lumot kirtildi!")
else:
    print("Noto'g'ri ma'lumot kiritildi!")

if age < "18":
    summa = sum / 100 * 10
    sum = sum - summa
    print("10% chegirma bilan summa bo'ldi:", sum)
elif age >= "18" and age < "60":
    print("Chegirma mavjud emas")
elif age > "60":
    summ = sum / 100 * 15
    sum = sum - summ
    print("15% chegirma bilan summa bo'ldi:", sum)