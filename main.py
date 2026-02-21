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

