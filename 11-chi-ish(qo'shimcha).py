ball = int(input("Imtihon ballingizni kiriting: "))

if ball > 100 and ball < 0:
    print("Ball noto'g'ri kiritildi")
elif ball > 0 and ball <= 59:
    print("Yiqildingiz")
elif ball >= 60 and ball <= 79:
    print("Yaxshi")
elif ball >= 80 and ball <= 89:
    print("Juda yaxshi")
elif ball >= 90 and ball >= 100:
    print("A'lo")