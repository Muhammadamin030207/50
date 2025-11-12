# 1
def qoshish(son1,son2,son3):
    return son1+son2+son3
print(qoshish(18,32,34))
# 2
def katta(soz):
    return soz.upper()
print(katta("salom"))
# 3
def kvadrat(son):
    return son ** 2
print(kvadrat(12))
# 4
def salom(ism):
    return f"Salom , {ism}!"
print(salom("Azizbek"))
# 5
def ortacha(son1:int, son2:int)-> float:
    return (son1+son2)/2
print(ortacha(13,43))
# 6
def eng_katta(sonlar):
    return max(sonlar)
print(eng_katta([12,32,43,54,7,98,3276,23,1265,7643,8743,]))
# 7
def uzunlik(matn):
    return len(matn)
print(uzunlik("python, funksiyalari: def while, for, append, sort, lambda, *args, **kwargs"))
# 8
def kopaytma(*args):
    natija = 1
    for son in args:
        natija = natija * son
    return natija
print(kopaytma(21,23,43))
# 9
def malumot(**kwargs):
    for qol in kwargs.keys():
        print(kwargs[qol])
malumot(  ism="Muhammadamin", familiya="Xakimjonov", yosh=15,  )
# 10
def juft_toq(son):
  if son % 2 == 0:
      return "Juft"
  else:
      return "Toq"
print(juft_toq(7))
# 11                
def kichik(son1,son2,son3):
    return min(son1,son2,son3)
print(kichik(21,32,45))
# 12 
def soz(matn):
    return len(matn.split())
print(soz("Bugun havo issiq"))
# 13
def soz(*args):
    matn = ""
    for soz in args:
        matn = matn + soz + " "
    return matn
print(soz("Salom", "dunyo", "yaxshimisiz"))
# 14
def baholar(**kwargs):
    baho = ""
    for fan in kwargs:
        baho = baho + fan + ":" + str(kwargs[fan]) + " "
    return baho
print( baholar(Math=5, Fizika=4, Ingliz_tili=5))
# 15
def ortacha(*args):
    sonlar = 0
    for son in args:
        sonlar = sonlar + son
    return sonlar / len(args)
print(ortacha(5, 6, 9, 12))
# 16
def faktorial(son):
    natija = 1
    for i in range(1, son + 1):
        natija = natija * i
    return natija
print(faktorial(5))
# 17
def teskari(matn):
    return matn[::-1]
print(teskari("python"))
# 18
def args(*args):
    return max(args)
print(args(3, 7, 2, 9, 5))
# 19
def kalitlar(**kwargs):
    return list(kwargs.keys())                           
print(kalitlar(ism="Azizbek", yosh=20, shahar="Toshkent"))
# 20                                                    
def yigindi(son):
    return sum(range(1, son + 1))                                        
print(yigindi(10))               
# 21
def juft_sonlar(sonlar):
    yangi = []
    for son in sonlar:
        if son % 2 == 0:
            yangi.append(son)
    return yangi
print(juft_sonlar([1, 2, 3, 4, 5])) 
# 22
def eng_uzun_matn(*args):
    uzun = ""
    for matn in args:
        if len(matn) > len(uzun):
            uzun = matn
    return uzun
print(eng_uzun_matn("olma", "banan", "shaftoli"))
# 23
def jami_summa(**kwargs):
    return sum(kwargs.values())
print(jami_summa(olma=5000, banan=3000, shaftoli=4000))
# 24
def fibonacci(son):
    if son <= 1:
        return son
    else:
        return fibonacci(son - 1) + fibonacci(son - 2)
print(fibonacci(7))
# 25
def kopaytir(son):
    def ichki():
        return son * 2
    return ichki()
print(kopaytir(5))
# 26
def harf(matn):
    def ichki():
        return matn.upper()
    return ichki()
print(harf("salom"))  
# 27
def ortacha(*args):
    return sum(args) / len(args)
print(ortacha(2, 4, 6)) 
# 28
def musbatlar(sonlar):
    yangi = []
    for son in sonlar:
        if son > 0:
            yangi.append(son)
    return yangi
print(musbatlar([-1, 0, 3, 5]))   
# 29
def unli_soni(matn):
    sana = 0
    for harf in matn:
        if harf in "aeiouAEIOU":
            sana = sana + 1
    print("Unlilar soni:", sana)
unli_soni("Salom dunyo")
# 30
def malumot(**kwargs):
    for qol in kwargs.keys():
        print(kwargs[qol])

malumot(  ism="Muhammadamin", familiya="Xakimjonov", yosh=15,)
# 31
def prime_number(son):
    if son < 2:
        return False
    for boluvchi in range(2, son,1):
        if son % boluvchi == 0:
            return False
    else: 
        return True
print(prime_number(17))
# 32
def tartibla(*args):
    royxat = list(args)
    royxat.sort()
    return royxat
print(tartibla(5, 1, 3, 2)) 
# 33
def sozlarga(matn):
    def ichki():
        return matn.split(" ")
    return ichki()
print(sozlarga("Men dasturlashni o'rganaman")) 
# 34
def ortacha(**kwargs):
    jami = 0
    for qiymat in kwargs.values():
        jami += qiymat
    return jami / len(kwargs)
print(ortacha(math=5, fizika=4, ingliz_tili=5))
# 35 
def birlashtir(royxat):
    satr = ""
    for I  in royxat:
        satr = satr + str(I) + ", "
    return satr
print(birlashtir(["olma", "banan", "nok"]))
# 36
def kop(royxat):
    return max(royxat, key=royxat.count)

print(kop([1, 2, 2, 3, 2, 4]))
# 37
def unikal(*args):
    return list(set(args))

print(unikal(1, 2, 2, 3, 3, 4))
# 38
def boluvchilar(son):
    royxat = []
    for i in range(1, son + 1):
        if son % i == 0:
            royxat.append(i)
    return royxat

print(boluvchilar(6))
# 39
def qimmat(**kwargs):
    return max(kwargs, key=kwargs.get)

print(qimmat(olma=5000, banan=7000, nok=4000))

print(qimmat([1, 3, 2, 4, 5]))
# 40
def mediana(royxat):
    royxat.sort()
    n = len(royxat)
    return royxat[n // 2]

print(mediana([1, 3, 2, 4, 5]))
# 41
def palindromlar(*args):
    return [s for s in args if s == s[::-1]]

print(palindromlar("kok", "olma", "anna", "salom"))
# 42
def katta_harfli(matn):
    sozlar = matn.title()
    return sozlar

print(katta_harfli("salom dunyo yaxshi kun"))
# 43

# 44
def kopaytma(**kwargs):
    natija = 1
    for qiymat in kwargs.values():
        if isinstance(qiymat, (int, float)):
            natija *= qiymat
    return natija

print(kopaytma(son1=2, son2=3, son3=4))
# 45
def daraja(son1, son2):
    def ichki():
        return son1 ** son2
    return ichki()

print(daraja(2, 3))
# 46
def tartib_chastota(royxat):
    return sorted(royxat, key=royxat.count, reverse=True)

print(tartib_chastota([4, 2, 2, 3, 3, 3, 1]))
# 47 
def alfavit(*args):
    return sorted(args)

print(alfavit("olma", "banan", "anor"))
# 48
def fanlar_boyicha(**kwargs):
    matematika = []
    fizika = []
    for ism, fan in kwargs.items():
        if fan == "Matematika":
            matematika.append(ism)
        if fan == "Fizika":
            fizika.append(ism)
    print("Matematika:", matematika)
    print("Fizika:", fizika)

fanlar_boyicha(Ali="Matematika", Vali="Fizika", Diyor="Matematika")
# 49
def kvadratlar(royxat):
    natija = []
    for x in royxat:
        natija.append(x ** x)
    return natija

print(kvadratlar([1, 2, 3, 4]))
# 50
def faktorial(son):
    natija = 1
    for i in range(1, son + 1):
        natija *= i
    return natija

print(faktorial(5))





                                                                                                                                                                                                                                                                                                    