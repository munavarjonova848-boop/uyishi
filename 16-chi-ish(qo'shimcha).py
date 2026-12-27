sum = float(input("Xarid summasini kiriting: "))

if sum < 100000:
    print("Bonus yo'q")
elif sum >= 100000 and sum <= 299000:
    print("5 000 so'm bonus")
elif sum >= 300000 and sum <= 499000:
    print("15 000 so'm bonus")
elif sum >= 500000:
    print("30 000 so'm bonus")