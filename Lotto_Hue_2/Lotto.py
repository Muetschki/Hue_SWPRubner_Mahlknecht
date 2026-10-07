import random

number = 1
index = 0
DicZahlen = {}
for i in range(1, 46):
    DicZahlen[i] = 0

Lottozahlen = []

while index < 45:
    Lottozahlen.append(number)
    number += 1
    index += 1

def ziehung(p):
    n = 44
    for i in range(p):
        x = random.randint(0, n)
        Lottozahlen[n], Lottozahlen[x] = Lottozahlen[x], Lottozahlen[n]
        n -= 1

    print(Lottozahlen[39], Lottozahlen[40], Lottozahlen[41], Lottozahlen[42], Lottozahlen[43], Lottozahlen[44])


ziehung(6)
    
def statistik(p):
    for i in range(p):
        ziehung(6)

        for zahl in Lottozahlen[39:45]:
            DicZahlen[zahl] += 1

    for zahl in DicZahlen:
        print(zahl, "wurde", DicZahlen[zahl], "Mal gezogen")


statistik(1000)