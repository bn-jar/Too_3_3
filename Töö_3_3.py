
# coding: iso-8859-1 -*-
import math

print("*** Arvude mäng ***")
print()
#'''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
while 1:
    try:
        # lõpus oli üks ')' puudu, ja alguses oli üleliigne '('
        a = abs(int(input("Sisesta täisarv => ")))
        break
    except ValueError:
         print("See ei ole täisarv")
#'''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
if a == 0:
    print("Nulliga pole mõtet midagi teha")
else:
#'''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
    print("Määrame, mitu paaris- ja mitu paaritut numbrit arvus on.")
    # seda printi pole vaja
    # print
    # võrdluse asemel ehk kahe '=' asemel peab olema üks '='
    c = a; b = a
    paaris = 0
    paaritu = 0
    # peab olema ':', mitte ';'
    while b > 0:
            # peab olema kaks '='
            if b % 2 == 0:
                # parem on kasutada += mitte =+
                paaris += 1
            else:
                paaritu += 1
            # üleliigne tühik
            b = b // 10
    
    # komad on puudu
    print("Paaris:", paaris)
    print("Paaritu:", paaritu)
    print()
#''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
    print("*Pöörame* sisestatud arvu ümber")
    print()
    pooratud = str(a)[::-1]
    b = int(pooratud)

    print("*Pööratud* arv", pooratud)
    print()
#''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
    # alguses oli üleliigne '('
    print("Kontrollime Syracuse’i hüpoteesi")
    print()
    sammud = 0
    # peab olema kaks '='
    if c % 2 == 0:
        print(f"{a} - Paaris arv. Jagame 2-ga.")
    else:
        print(f"{a} - Paaritu arv. Korrutame 3-ga, liidame 1 ja jagame 2-ga.")
    suurim = 0
    while c != 1:
            # peab olema kaks '='
            if c % 2 == 0:
                    # peab olema üks '='
                    c = c / 2
            else:
                    # peab olema üks '='
                    c = (3*c + 1) / 2
            # üks '"' oli puudu
            truncated = math.trunc(c)
            print(truncated, end=" ")
            sammud += 1
            if truncated > suurim:
                suurim = truncated
    print()
    # peab olema '"', mitte ''
    print("Teoreem on tõestatud")
    print("Samme: ", sammud)
    print("Suurim arv jadas: ", suurim)