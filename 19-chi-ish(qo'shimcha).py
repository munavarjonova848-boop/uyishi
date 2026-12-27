zaryad = int(input("Telefoningiz zaryadini kiriting: "))

if zaryad >= 0 and zaryad <= 10:
    print("Zaryad juda kam")
elif zaryad >= 11 and zaryad <= 30:
    print("Zaryad kam")
elif zaryad >= 31 and zaryad <= 70:
    print("Zaryad o'rtacha")
elif zaryad >= 71 and zaryad <= 100:
    print("Zaryad yaxshi")
else:
    print("Noto'g'ri qiymat kiritildi")