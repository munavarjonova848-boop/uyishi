tezlik = int(input("Avtomobil tezligini kiriting: "))

if tezlik == 0:
    print("Avtomobil to'xtagan")
elif tezlik >= 1 and tezlik <= 60:
    print("Past tezlik")
elif tezlik >= 61 and tezlik <= 100:
    print("O'rtacha tezlik")
elif tezlik >= 101 and tezlik <= 120:
    print("Yuqori tezlik")
elif tezlik > 120:
    print("Tezlik me'yordan yuqori")
else:
    print("Noto'g'ri tezlik kiritildi")