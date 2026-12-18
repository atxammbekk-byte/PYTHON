
#                    Iltimos ushbu matnni oqib chiqing song amallarni bajarishga harakat qiling!!!


"""Python — sodda sintaksisga ega, o‘qilishi oson va backend, DevOps, sun'iy intellektda yetakchi dasturlash tili.
Interpretator — biz yozgan Python kodini kompyuter tushunadigan mashina tiliga o‘girib, qatorma-qator bajaruvchi maxsus dastur.
O‘rnatish paytida "Add python.exe to PATH" katagini belgilash shart, aks holda tizim terminalda python buyrug‘ini topa olmaydi.
O‘rnatilgan versiyani tekshirish uchun terminalda python --version buyrug‘i beriladi.
Terminalda python deb yozilganda interaktiv rejim (REPL) ochiladi va >>> belgisi chiqadi.
Ilk dasturimiz print("Hello, World!") funksiyasi orqali matnni ekranga chiqaradi.
Katta dasturlar faylda saqlanadi va ularning kengaytmasi .py bo‘ladi."""

# # QOSHIMCHA MA'LUMOTLAR: -------------->>>

"""Nega aynan Python va backend?
Backend — bu foydalanuvchi ko‘rmaydigan, ammo sayt yoki ilovaning barcha mantiqiy jarayonlari, xavfsizligi va ma'lumotlar bazasi boshqariladigan server qismidir. Masalan, Telegramda xabar yozganingizda uni qabul qilish, do‘stingizga yetkazish, bazada saqlash va botlarni ishlatish backend hisoblanadi. Python tili o‘zining tezkorligi, qulayligi va ulkan ekotizimi tufayli backend va DevOps sohasida dunyodagi birinchi raqamli tanlovlardan biridir.

PATH o‘zi nima va u nega muhim?
Tasavvur qiling, siz katta kutubxonadasiz. Agar kitoblar ro‘yxati (katalog) bo‘lmasa, kerakli kitobni topish uchun har bir xonani birma-bir ko‘rib chiqishingiz kerak bo‘ladi. Operatsion tizimdagi PATH tizim o‘zgaruvchisi ham xuddi shunday katalogdir. Siz terminalda biror buyruq yozganingizda (masalan, python), operatsion tizim uni aynan PATH ro‘yxatida ko‘rsatilgan papkalardan qidiradi. Agar o‘rnatishda "Add to PATH" belgilanmasa, kompyuter Python qayerda joylashganini bilmay qoladi.

Interaktiv rejim (REPL) vs Kod muharriri
Python ikki xil usulda ishlaydi:

Interaktiv rejim (REPL - Read-Eval-Print Loop): Terminalda python deb kiritsangiz ochiladi. Har bir qator yozilishi bilan darhol natija beradi. Tezkor hisob-kitoblar va yangi buyruqlarni sinab ko‘rish uchun juda qulay.
Skript (fayl) rejimi: Kod main.py kabi faylga yoziladi va python main.py orqali ishga tushiriladi. Barcha professional loyihalar aynan shu usulda yoziladi.
Odatiy xatolar
Print("Salom") — Python katta va kichik harflarni farqlaydi (case-sensitive). Funksiya nomi kichik harflar bilan print() bo‘lishi kerak.
print(Salom) — Matnlar albatta qo‘shtirnoq yoki birtirnoq ichida bo‘lishi lozim: print("Salom"). Aks holda NameError yuzaga keladi.
Qo‘shtirnoqni yopishni unutish: print("Salom) — bu SyntaxError (EOL while scanning string literal) xatosiga olib keladi.

Ozgaruvchilar (Variables)
# Ozgaruvchi — bu ma'lumotlarni saqlash uchun ishlatiladigan nomlangan
 joy. Masalan, yoshni saqlash uchun age nomli o‘zgaruvchi yaratish mumkin: age = 25. O‘zgaruvchilar nomi harflar, raqamlar va pastki chiziq (_) dan iborat bo‘lishi mumkin, lekin raqam bilan boshlanmasligi kerak."""

# Atamalar lug'ati: ------->>>>

"""
3 - str (string)	Belgilar ketma-ketligi, matn toifasi ("Salom")
1 - int (integer)	Butun sonlar toifasi (10, -5, 0)
2 - float	O‘nli kasr sonlar toifasi (3.14, 0.5)
4 - bool (boolean)	Mantiqiy toifa (True yoki False)
5 - type()	Qiymat yoki o‘zgaruvchining toifasini aniqlovchi funksiya
"""

# Python dasturlash tili codeni tepadan pastga qarab oqiydi va bajaradi. Shuning uchun codeni yozishda tartibga e'tibor berish muhim. Qayerda joylashganiga etibor berish kerak.


# Python dasturlash tilida ma'lumot turlari ikki xil bo‘ladi: primitive (oddiy) va non-primitive (murakkab).
# Primitive (oddiy) ma'lumot turlari: ------>

str = "Salom, dunyo!"  # Matnli o‘zgaruvchi
int = 25               # Butun sonli o‘zgaruvchi
float = 3.14          # O‘nlik sonli o‘zgaruvchi
bool = True            # Mantiqiy o‘zgaruvchi (True yoki False)

# Ozgaruvchilarni ekranga chiqarish:

print(str)   # Matnni ekranga chiqaradi
print(int)   # Butun sonni ekranga chiqaradi
print(bool)  # Mantiqiy qiymatni ekranga chiqaradi
print(float) # O‘nlik sonni ekranga chiqaradi

# Ozgaruvchilarni o‘zgartirish mumkin:
str = "Yangi matn" 
int = 50
bool = False
float = 2.71

# print(str, int, bool, float) # Yangi qiymatlarni ekranga chiqaradi
# bu ozgaruvchilar joylashuviga etibor bering.


# Satr (string) bu belgilar ketma-ketligi bo‘lib, matnni ifodalaydi. U qo‘shtirnoq (" ") yoki birtirnoq (' ') va kop gapli matnlar uchun (""" """) ichida yoziladi. Masalan: "Salom", 'Python' , """Katta matn...""".
satr = "Python dasturlash tili"
satr2 = 'Python dasturlash tili'
satr3 = """Python dasturlash tili bolip u bizga shularni orgatadi..."""

# Son (number) bu raqamlar bilan ifodalangan ma'lumot bo‘lib, ular butun son (int) . Masalan: 10, -5.
son = 10
son2 = -5

# O‘nlik son (float) bu raqamlar bilan ifodalangan ma'lumot bo‘lib, ular o‘nlik son (float) . Masalan: 3.14, 2.71.
float1 = 2.71
float2 = 3.14

# Mantiqiy (boolean) bu faqat ikkita qiymatga ega bo‘lgan ma'lumot turi: True (rost) yoki False (yolg‘on). Masalan: True, False.
mantiqiy1 = True
mantiqiy2 = False

# Katta harf bilan kichik harf bir biriga teng emasligini unutmang: Str va str, Int va int, Bool va bool, Float va float — bu to‘rt xil o‘zgaruvchi hisoblanadi.

print("str" == "Str") # False 
print("int" == "Int") # False
print("bool" == "Bool") # False
print("float" == "Float") # False

# Ozgaruvchilarni birlashtirish va ularni ekranga chiqarish uchun f-stringlardan foydalanish mumkin:
print(f"Matn: {str}, Butun son: {int}, Mantiqiy qiymat: {bool}, O‘nlik son: {float}")

# Ozgaruvchilar bilan ishlashda ularning turini tekshirish uchun type() funksiyasidan foydalanish mumkin:
print(type(str))   # <class 'str'>
print(type(int))   # <class 'int'>
print(type(bool))  # <class 'bool'>
print(type(float)) # <class 'float'>

# Non-primitive (murakkab) ma'lumot turlari: ------>
# Bularni keyingi darslarda batafsil o‘rganamiz, lekin qisqacha ularni keltirib o‘tamiz:

list = [1, 2, 3, 4, 5]  # Ro‘yxat (list) o‘zgaruvchi
tuple = (1, 2, 3, 4, 5)  # Kortej (tuple) o‘zgaruvchi
dict = {"name": "Ali", "age": 25}  # Lug'at (dict) o‘zgaruvchi
set = {1, 2, 3, 4, 5}  # To‘plam (set) o‘zgaruvchi

# list bu o‘zgaruvchi ichida tartiblangan elementlar saqlanadi va ular o‘zgartirilishi mumkin.
numbers = [1, 2, 3]

# tuple bu o‘zgaruvchi ichida tartiblangan elementlar saqlanadi, lekin ular o‘zgartirilmaydi.
coordinates = (10, 20)

# dict bu o‘zgaruvchi ichida kalit-qiymat juftliklari saqlanadi va ular o‘zgartirilishi mumkin.
person = {"name": "Ali", "age": 25}

# set bu o‘zgaruvchi ichida tartibsiz va takrorlanmaydigan elementlar saqlanadi va ular o‘zgartirilishi mumkin.
unique_numbers = {1, 2, 3, 4, 5}
