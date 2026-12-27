internet = int(input("Internet tezligini kiriting: "))

if internet < 5:
    print("Juda sekin")
elif internet > 5 and internet <= 20:
    print("Sekin")
elif internet >= 21 and internet <= 50:
    print("O'rtacha")
elif internet >= 51 and internet <= 100:
    print("Tez")
elif internet > 100:
    print("Juda tez")
else:
    print("😯😯")