import random

Mapa_kart = {'J':2 ,'Q':3,'K':4,'A':11 }

def wartosc(karta , sum ):
    if isinstance(karta, int):
        return karta
    elif (karta == 'A' and sum > 10):
        return 1
    else :
        return Mapa_kart[karta]

rozgrywka = ''
wartosci = [2,3,4,5,6,7,8,9,10,'J','Q','K','A']
twojaSuma = 0 
krupierSuma = 0
twojeKarty = []
kartyKrupiera = []
for i in range(2):
    kartaTwoja = random.choice(wartosci)
    kartKrupiera = random.choice(wartosci)
    twojeKarty.append(kartaTwoja)
    kartyKrupiera.append(kartKrupiera)
    twojaSuma += wartosc(kartaTwoja,twojaSuma)
    krupierSuma += wartosc(kartKrupiera,krupierSuma)
    
print("========= Czas zacząc grę =========")
while True :
    print(f"Twoje karty  : {twojeKarty} , suma = {twojaSuma}")
    print(f"Karty krupiera : {kartyKrupiera} , suma = {krupierSuma}")

    rozgrywka = input("Grasz dalej podaj (Y) or (N)?\n\t")
    
    if(rozgrywka == 'N'):
        while krupierSuma < 18:
            kartKrupiera = random.choice(wartosci)
            kartyKrupiera.append(kartKrupiera)
            krupierSuma += wartosc(kartKrupiera,krupierSuma)
            print(f"\nKarty krupiera : {kartyKrupiera} , suma = {krupierSuma}")
        if krupierSuma > 21 :
            print("\nWygrałeś ")
            print(f"Twoje karty  : {twojeKarty} , suma = {twojaSuma}")
            print(f"Karty krupiera : {kartyKrupiera} , suma = {krupierSuma}")
            break
        if krupierSuma > twojaSuma:
            print("\nPrzegraleś")
            print(f"Twoje karty  : {twojeKarty} , suma = {twojaSuma}")
            print(f"Karty krupiera : {kartyKrupiera} , suma = {krupierSuma}")
            break
        elif krupierSuma < twojaSuma:
            print("\nWygrałeś ")
            print(f"Twoje karty  : {twojeKarty} , suma = {twojaSuma}")
            print(f"Karty krupiera : {kartyKrupiera} , suma = {krupierSuma}")
            break
        elif krupierSuma == twojaSuma:
            print("\nRemis ")
            print(f"Twoje karty  : {twojeKarty} , suma = {twojaSuma}")
            print(f"Karty krupiera : {kartyKrupiera} , suma = {krupierSuma}")
            break
            
    kartKrupiera = random.choice(wartosci)
    twojeKarty.append(kartaTwoja)
    twojaSuma += wartosc(kartaTwoja,twojaSuma)
    
    if(twojaSuma >21):
        print("\nPrzegraleś")
        print(f"Twoje karty  : {twojeKarty} , suma = {twojaSuma}")
        print(f"Karty krupiera : {kartyKrupiera} , suma = {krupierSuma}")
        break
    
    

