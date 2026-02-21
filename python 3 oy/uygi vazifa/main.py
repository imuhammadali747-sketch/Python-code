# print("Ushbu dstur ila a'zolarni oyligini hisoblovchi dastur!")

# uydagilar = []
# umumiy_oylik = 0


# while True:
#     ism = input("Ism kiriting: ")
#     if ism == "stop":
#         break
#     uydagilar.append(ism)

# for inson in uydagilar:
#     oylik = int(input(f"{inson}ga oylikni kiriting: "))
#     umumiy_oylik += oylik

# print(f"Ummumiy oilamizdagi oylik: {umumiy_oylik}")


# ############### 1 ############

# def juft_son(sonlar):
#     for son in sonlar:
#         if son % 2 == 0:
#             print(son)


# juft_son([1,2,3,4,5,6,7,8,9,10,11,12])

# ############# 2  ###############
# def uzunlik(matn):
#     print(len(matn))

# uzunlik("python")

# ########### 3 ###############
# def manfiy_son(son):
#     for num in son:
#         if num >= 0:
#             print(num)

# manfiy_son([-1,-2,-3,4,8,9,-14])

# ########## 4 #########

    
# ########## 5 ####

# 1. function bilan berilgan listdagi sonlarni juftini chiqarsin - bajarildi
# 2. function bilan berilgan str ni uzunligini aniqlasin
# 3. function bilan berilgan listdagi manfiy sonlarni olib tashlash
# 4. function bilan berilgan str ni teskari qilib qaytarish
# 5. function bilan berilgan listdagi juft sonlarni yig'indisini aniqlash


# Uyga Vazifa
# 1. function list qabul qilishi kerak va shunday javob qaytarishi kerak
# [ "Oyatillo", "Afzalbek", "Qudratillo", "Ibrohim" ] -> [ "O", "A", "Q", "I" ]

# 2. function 3 va undan ortiq parametrli function yaratib kelish

# 3. function bilan default parametr ishlatib kelish

# 4. function ga tenglab argument ishlatib kelish

# 5. tepadagi barchasidan foydalanib murakkab function tuzib kelish

# ############## 1 #################
# def ismlar(list):
#     bosh_harf = []
#     for ism in list:
#         bosh_harf.append(ism[0])   
#     print(bosh_harf)  

# ismlar(["Oyatillo", "Afzalbek", "Qudratillo", "Ibrohim"])            

# ############ 2 #############
# 1
# def sonlar(a, b, c):
#     print(a + b + c)

# sonlar(2,5,8)
# 2 
# def talabalar(ism, yosh, kurs):
#     print("Ism:", ism)
#     print("Yosh:", yosh)
#     print("Kurs:", kurs)

# talabalar("Muhammadali" , 12 , "Algoritm" )
# talabalar("Firdavs" , 12 , "Algoritm")
# 3 
# def ismlar(ism1,ism2,ism3):
#     print(ism1,ism2,ism3)

# ismlar("Afzalbek","Oyatillox","Abdurahmon")
# ############## 3 ###############
# def salom(ism="Mehmon"):
#     print("Salom,", ism)

# salom() # default
# salom("Ali") # yuborish va jonatish

# ######## 4 ##############
# def xabarnoma(ism, xabar="Salom"):
#     print(xabar, ism)

# xabarnoma(xabar = "Nimagap kursdosh",ism = "Afzalbek")

# ############### 5 ##################
 
# def ism_qabul_qil(ismlar, katta=True):
#     bosh_harf = []

#     for ism in ismlar:
#         harf = ism[0]        
#         if katta:
#             harf = harf.upper()
#         else:
#             harf = harf.lower()

#         bosh_harf.append(harf)

#     print(bosh_harf)

# ism_qabul_qil("alisher",)
# ############# ###########

# print("Dasturimiz siz yoqtirgan mevalar")

# def yoqtirgan_meva():
#     mevalar = []

#     while True:
#         print("Menu:")
#         print("1. Qidiruv - poisk")
#         print("2. Meva qo'shish")
#         print("3. Meva ayrish")
#         print("4. Mevalarni ko'rish")
#         print("5. Chiqish")
#         menu = input("Menu ni tanlang: ")

#         if menu == "2":
#             while True:
#                 meva = input("Yoqtirgan mevangizni kiriting: ")

#                 if meva == "stop":
#                     break

#                 mevalar.append(meva)
#         elif menu == "3":
#             print(f"{mevalar}dan qay birini ochirishni xoxlaysiz ?")
#             while True:
#                 meva = input("O'chirmoqchi bolgan mevani kiriting: ")
#                 if meva == "stop":
#                     break 
#                 mevalar.remove(meva)
#         elif menu == "1":
#                 while True: 
#                     qidiruv = input("Qiduruvdagi meva kiriting: ")
#                     if qidiruv == "stop":
#                         break
#                     elif qidiruv in mevalar :
#                         print("Bu meva mavjud")
#                     else: 
#                         print("Bu meva mavjud emas!")
#         elif menu == "4":
#             print(f"Siz yo'qtirgan mevalar: {mevalar}")
        
#         else:
#             break

# yoqtirgan_meva()

# Uyga vazifa ushbu dasturga yangi Meva izlash degan menu qo'shib kelish





# Uygi vazifa  - 1. shuni yozib kelish tekshirib olaman
              #  2. o'tilgan mavzuga doir 7ta dan misol yozib kelish
# ##########topshiriq #############
# 1 ceil
# print(math.ceil(8.2))
# print(math.ceil(3.4))
# print(math.ceil(-5.1))
# print(math.ceil(-7.9))
# print(math.ceil(-3.9))
# print(math.ceil(6.8))
# print(math.ceil(-4.5))
# 2 floor
# print(math.floor(2.9))
# print(math.floor(2.9))
# print(math.floor(-1.5))
# print(math.floor(-7.9))
# print(math.floor(-9.1))
# print(math.floor(5.9))
# print(math.floor(-9.4))
# 3 pow
# print(math.pow(2, 3))
# print(math.pow(4, 1))
# print(math.pow(9, 7))
# print(math.pow(9, 1))
# print(math.pow(4, 5))
# print(math.pow(7,4))
# print(math.pow(5, 1))
# 4 sqrt
# print(math.sqrt(64))
# print(math.sqrt(81))
# print(math.sqrt(36))
# print(math.sqrt(54))
# print(math.sqrt(90))
# print(math.sqrt(45))
# print(math.sqrt(18))
# 5 trunc
# print(math.trunc(6.4))
# print(math.trunc(9.5))
# print(math.trunc(-7.1))
# print(math.trunc(2.7))
# print(math.trunc(-3.4))
# print(math.trunc(-9.3))
# print(math.trunc(7.5))
# ---------------------------------------------------
# 1 random
# print(random.random())
# print(random.random() * 10)
# print(random.random() * 50)
# print(random.random() * -50)
# print(random.random() * 25)
# print(random.random() * -20)
# print(random.random() * -100)
# print(random.random() * 100)
# 2 randint
# print(random.randint(1, 50))
# print(random.randint(1, 10))
# print(random.randint(1, 40))
# print(random.randint(10, 100))
# print(random.randint(1, 150))
# print(random.randint(10, 200))
# print(random.randint(1, 250))
# 3 choice
# mahsulotlar = ["sement","shagal","qum","piska","sheben"]
# print(random.choice(mahsulotlar))

# mevalar = ["olma","apelsin","mango","banan"]
# print(random.choice(mevalar))

# mashinalar = ["mers","bmw","audi","chevrolet"]
# print(random.choice(mashinalar))

# oquv_qirol = ["rushka","daftar","qalam","guash"]
# print(random.choice(oquv_qirol))

# fermerlar = ["mevalar","sabzavotlar","achiqchilar"]
# print(random.choice(fermerlar))

# zavodlar = ["sement","qum","beton","shagal"]
# print(random.choice(zavodlar))

# magazinlar = ["qurilish molari","noutbuk","televizor","uy texnikalari"]
# print(random.choice(magazinlar))
 
# 4 shuffle
# magazinlar = ["qurilish molari","noutbuk","televizor","uy texnikalari"]
# random.shuffle(magazinlar)
# print(magazinlar)

# zavodlar = ["sement","qum","beton","shagal"]
# random.shuffle(zavodlar)
# print(zavodlar)

# fermerlar = ["mevalar","sabzavotlar","achiqchilar"]
# random.shuffle(fermerlar)
# print(fermerlar)

# oquv_qirol = ["rushka","daftar","qalam","guash"]
# random.shuffle(oquv_qirol)
# print(oquv_qirol)

# mashinalar = ["mers","bmw","audi","chevrolet"]
# random.shuffle(mashinalar)
# print(mashinalar)

# mevalar = ["olma","apelsin","mango","banan"]
# random.shuffle(mevalar)
# print(mevalar)

# mahsulotlar = ["sement","shagal","qum","piska","sheben"]
# random.shuffle(mahsulotlar)
# print(mahsulotlar)


######################### ########################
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
