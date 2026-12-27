havo = int(input("Havo haroratini kiriting: "))

if havo <= 0:
    print("Sovuq")
elif havo > 0 and havo <= 15:
    print("Salqin")
elif havo >= 16 and havo <= 25:
    print("Iliq")
elif havo >= 26 and havo <= 35:
    print("Issiq")
elif havo > 35:
    print("Juda issiq")