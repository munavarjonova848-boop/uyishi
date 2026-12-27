matn = input("Matn kiriting: ")

matn.islower()

if matn.startswith("salom"):
    print("Salomlashuv mavjud")
elif matn.endswith("xayr"):
    print("Xayrlashuv mavjud")
elif "python" in matn:
    print("Python haqida gap ketmoqda")
else:
    print("Kerakli so'z mavjud emas")