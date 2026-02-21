########################## Professional kalkulayator ##########################
# print("Professional kalkulayator menu ni tanlang")

# while True:
#     print("1. Qoshish+")
#     print("2. Ayrish-")
#     print("3. Bolish/")
#     print("4. Ko'paytirish*")
#     print("5. Daraja**")
#     print("6. Foiz%")
#     print("7. Chiqish <<<>>>")
#     tanlov = input("1 dan 7 gacha tanlang: ")

#     if tanlov == "7":
#         print("Dastur tugadi")
#         break

#     if tanlov == "1":
#         birinchi = int(input("Birinchi qiymatni kiriting: "))
#         ikkinchi = int(input("Ikkinchi qiymat kiriitng: "))
#         print("Qoshish+")
#         print(f"Javob: {birinchi+ikkinchi}")

#     if tanlov == "2":
#         birinchi = int(input("Birinchi qiymatni kiriting: "))
#         ikkinchi = int(input("Ikkinchi qiymat kiriitng: "))
#         print("Ayrish-")
#         print(f"Javob: {birinchi-ikkinchi}")

#     if tanlov == "3":
#         birinchi = int(input("Birinchi qiymatni kiriting: "))
#         ikkinchi = int(input("Ikkinchi qiymat kiriitng: "))
#         print("Bolish/")
#         print(f"Javob: {birinchi/ikkinchi}")
    
#     if tanlov == "4":
#         birinchi = int(input("Birinchi qiymatni kiriting: "))
#         ikkinchi = int(input("Ikkinchi qiymat kiriitng: "))
#         print("Ko'payrtirish*")
#         print(f"Javob: {birinchi*ikkinchi}")

#     if tanlov == "5":
#         birinchi = int(input("Birinchi qiymatni kiriting: "))
#         ikkinchi = int(input("Ikkinchi qiymat kiriitng: "))
#         print("Daraja**")
#         print(f"Javob: {birinchi**ikkinchi}")

#     if tanlov == "6":
#         birinchi = int(input("Birinchi qiymatni kiriting: "))
#         ikkinchi = int(input("Ikkinchi qiymat kiriitng: "))
#         print("Foiz%")
#         print(f"Javob: {birinchi%ikkinchi}")

    





# ######################### Kompaniya ishchilari oyligini hisoblash ########################
# print("Kompaniya ishchilari oyligini hisoblash")

# ishchilar = []
# mahsulotlar = []
# mahsulot_narxlari = []

# while True:
#     ishchi = input("Ism kiriting: ")
#     if ishchi == "stop":
#         break
#     ishchilar.append(ishchi)

# while True:
#     mahsulot = input("Mahsulot kiriting: ")
#     if mahsulot == "stop":
#         break
#     mahsulotlar.append(mahsulot)

# for num in mahsulotlar:
#     narx = float(input(f"{num}ga narx kiriting: "))
#     mahsulot_narxlari.append(narx)

# for ishchi in ishchilar:
#     oylik = 0
#     for narx in mahsulot_narxlari:
#         oylik += narx * 0.1
#     print(f"{ishchi}ni oyligi: {oylik} so'm")
    



####################### #################################

# function - fankshin
# def nima ? - bu bizga kodlarimizni qachonki biz def dan foydalanamangunimizgacha ishlaydi va def bilan bir nechta ammalarni bajarish mumkin

# def salomlash(ism,yosh): # paremetr - qabul qilish
#     print(f"Assalomu aleykum {ism},mening yoshim: {yosh}")

# salomlash("Muhammad ali",12) # argument - jonatish
# salomlash("Hilola",17)
# salomlash("Ibrohim",65)
# salomlash("Husnida",63)
# salomlash("Zilola",13)




# def hisoblash(amal):
#     a = int(input("Birinchi son kirting: "))
#     b = int(input("Ikkinchi son kirting: "))

#     if amal == "+":
#         print(f"Javob: {a + b}")

#     if amal == "-":
#         print(f"Javob: {a - b}")

#     if amal == "/":
#         print(f"Javob: {a // b}")

#     if amal == "*":
#         print(f"Javob: {a * b}")

# hisoblash("+")
# hisoblash("")
# hisoblash("*")
# hisoblash("/")





####################### ################################


# def salomlash(soz,ism="Hali ismim yo'q"):
#     print(f"{soz},Mening ismim: {ism}")

# salomlash("salom nima gapla","oyatillo")
# salomlash("nima gapla jigar","afzalbek")
# salomlash(ism="ibrohim",soz="assalomu aleykum")
# salomlash("qaleysiz jigar",)
# salomlash("qaleysiz jigar","abrorbek")
        


############ ################
# return def , function dan qiymat qaytarish uchun

# default paremetr - functionga qiymat bermasak paremetrdagi qiymatni oladi aks holda biz bergan qiymatni oladi

# tenglab argument berish - functiong argumentni xuddi paremetrdagi ketma-ketlikda berishimiz uchun argumentga tenglab qiymat yuboramiz


# def qoshish(a,b):
#     return a + b

# print(qoshish(10,10))
# print(qoshish(14,5))
# print(qoshish(10,20))
# print(qoshish(100,100))


# def inson(ism,yosh):
#     return f"Ism: {ism} , Yosh: {yosh}"

# print(inson(yosh = 40 , ism = "Aziz"))

# print("Dasturimiz siz yoqtirgan mevalar")

# def yoqtirgan_meva():
#     mevalar = []

#     while True:
#         print("Menu:")
#         print("1. Meva qo'shish")
#         print("2. Meva ayrish")
#         print("3. Mevalarni ko'rish")
#         print("4. Chiqish")
#         menu = input("Menu ni tanlang: ")

#         if menu == "1":
#             while True:
#                 meva = input("Yoqtirgan mevangizni kiriting: ")

#                 if meva == "stop":
#                     break

#                 mevalar.append(meva)
#         elif menu == "2":
#             print(f"{mevalar}dan qay birini ochirishni xoxlaysiz ?")
#             while True:
#                 meva = input("O'chirmoqchi bolgan mevani kiriting: ")
#                 if meva == "stop":
#                     break 
#                 mevalar.remove(meva)
#         elif menu == "3":
#             print(f"Siz yo'qtirgan mevalar: {mevalar}")
        
#         else:
#             break

# yoqtirgan_meva()
#################### masalalar ######################
# 1. function 2ta parametr qabul qiladi va javob 2ta parametrni ko'paytirib qaytarishi kerak
# 2. function raqam qabul qiladi agar raqam juft bo'lsa "Juft" aks holda "Toq" deb qaytarishi kerak
# 3. function str qabul qiladi va strni teskari qilib qaytarishi kerak
# 4. function bool qabul qiladi va javob true bo'lsa "Ha" aks holda "Yoq" deb qaytarishi kerak
# 5. function 2ta parametr qabul qiladi va 1chi parametr son 2chi parametr str bo'ladi va javob strni shuncha son kabi takrorlab qaytarishi kerak
# 6. function list qabul qiladi va javob listdagi eng kichik sonni qaytarishi kerak
# 7. function list qabul qiladi va javob listdagi true larni sonini qaytarishi kerak
# 8. function str qabul qiladi va javob strdagi bo'sh joylarni olib tashlab qaytarishi kerak
# 9. function ism qabul qiladi va javob so'zga ism qo'shib qaytarishi kerak
# 10. function list qabul qiladi va javob listdagi yig'indini qaytarishi kerak
############## ####################
# 1
# def kopaytirish(a , b):
#     return a * b

# print(kopaytirish(5 , 14))
# 2 
# def juft_toq(son):
#     if son % 2 == 0:
#         return "Juft"
#     else:
#         return "Tog'"
    
# print(juft_toq(5))
# print(juft_toq(10))
# print(juft_toq(1))
# 3 
# def str_matn(matn):
#     return matn[::-1]

# print(str_matn("salom"))
# 4
# def bool(a):
#     if a == True:
#         return "Ha"
#     else:
#         return "Yoq"
    
# print(bool(True))
# 5
# def takrorla(son, matn):
#     natija = ""
#     i = 0
#     while i < son:
#         natija += matn
#         i += 1
#     return natija

# print(takrorla(5,"olma"))

# 6 
# def katta_kichik_son(son):
#     return min(son)
    
  
# print(katta_kichik_son([10,24,54,21,74]))
# 7
# def bool(a):
#     return 

# print(bool(True,False,False,True))
# 8
# def bosh_joy(matn):
#     return matn.replace(" ", "")

# print(bosh_joy("python dastur tili"))

# 9 
# def ismlar(ism):
#     return f"Assalomu aleykum Do'stim, mening ismim: {ism}"

# print(ismlar("Muhammad ali"))
# 10
# def yigindi(sonlar):
#     son = 0
#     for i in sonlar:
#         son += i
#     return son

# print(yigindi([1, 2, 3, 4, 5]))  




####################### Darslar ########################
# Python Module

import math
import random

#  ceil– sonni yuqoriga qarab yaxlitlaydi
# print(math.ceil(9.1))
# print(math.ceil(-5.2))
# print(math.ceil(-11.2))
# print(math.ceil(0.9))
# print(math.ceil(0.01))
# print(math.ceil(-0.5))


# floor – sonni pastga qarab yaxlitlaydi
# print(math.floor(-4))
# print(math.ceil(-4))
# print(math.floor(-22.1))
# print(math.floor(-22.9))
# print(math.ceil(12.09))
# print(math.floor(12.09))


# pow – sonni darajaga oshirish uchun
# print(math.pow(2, 3))


# sqrt – sonni ildizini aniqlash uchun
# print(math.sqrt(9))
# print(math.sqrt(64))


# trunc – sondan qoldiqni olib tashlaydi
# print(math.trunc(6.4))
# print(math.trunc(-3.4))


# -----------------------------------------------

# random – 0 dan 1 gacha tasodifiy son chiqaradi
# print(random.random())


# randint – ...dan ...gacha tasodifiy son chiqaradi
# print(random.randint(1, 30))


# choice – listdan tasodifiy qiymatni qaytaradi
# mevalar = ["olma", "mango", "avokado", "kiwi", "limon"]
# print(random.choice(mevalar))


# shuffle – listdagi qiymatlarni indeksini aralashtirib tashlaydi
# random.shuffle(mevalar)
# print(mevalar)




######################## Darslar ##########################
import math
import random
# 1
# def kichik_son(sonlar):
#     kichik = sonlar[0]

#     for son in sonlar:
#         if son < kichik:
#             kichik = son

#         return kichik

# print(kichik_son([2,5,7,9,7,42,5,4]))
# 2
# def katta_son(sonlar):
#     katta = sonlar[0]

#     for son in sonlar:
#         if son > katta:
#             katta = son

#     return katta

# print(katta_son([1,7,45,8,5,85,7,14,5,5,62]))
# 3
# def tasodifiy_qiymat(mevalar):
#     return random.choice(mevalar)

# print(tasodifiy_qiymat(["olma","apelsin","mango","banan"]))
# 4 
# def sonlar_darajasi(a,b):
#     return a ** b

# print(sonlar_darajasi(2,5))
# 5
# def ceil_floor(shart,son):
#     if shart == "ceil":
#         return math.ceil(son)
#     if shart == "floor":
#         return math.floor(son)

# print(ceil_floor("ceil",5.1))


#############################  ############################
# import math
# from math import pow , ceil , floor , sqrt , trunc
# from random import random , randint , choice

# print(ceil(4.5))
# print(random())


# import emoji
# emoji_str = "🌎 😍 💯 💁‍"
# print(emoji_str.encode('unicode_escape'))