
#                    Iltimos ushbu matnni oqib chiqing song amallarni bajarishga harakat qiling!!!


# Dars xulosasi:

"""Operator — ma'lumotlar ustida amal bajaruvchi belgi (+, ==, and). Operand — amal bajarilayotgan qiymat.
Ifoda (Expression) — hisoblanganda muayyan natija (qiymat) qaytaruvchi kod bo‘lagi.
Taqqoslash operatorlari (==, !=, <, >, <=, >=) har doim mantiqiy natija — True yoki False qaytaradi.
= belgisi o‘zlashtirish, == belgisi esa taqqoslash uchun xizmat qiladi; ularni almashtirib bo‘lmaydi.
and operatori barcha shartlar rost bo‘lgandagina True beradi; or operatori esa kamida bitta shart rost bo‘lsa True beradi.
not operatori mantiqiy natijani teskarisiga aylantiradi (not True -> False).
in va not in operatorlari biror element to‘plam yoki matn ichida bor-yo‘qligini tekshiradi."""

# Qo'shimcha ma'lumotlar: ---------->>>>

"""Nega ifodalar (expressions) muhim?
Backend tizimlarida har bir qaror ifodalar ustiga quriladi. Masalan:

Foydalanuvchi tizimga kirishga urinmoqda: parol_togrimi and hisob_faolmi
Mahsulot buyurtma qilinmoqda: omborda_bormi and balans >= narx
Ruxsat berish: rol == "admin" or rol == "moderator" Agar dasturchi operatorlar va ifodalarni mukammal bilmasa, tizimda xavfsizlik zaifliklari va hisob-kitob xatolari yuzaga keladi.
Qisqa tutashuvli baholash (Short-circuit evaluation)
Python and va or ifodalarini juda tejamkorlik bilan hisoblaydi:

and amali bajarilayotganda, agar birinchi shart False bo‘lsa, Python ikkinchi shartni hatto o‘qib ham o‘tirmaydi! Chunki natija baribir False bo‘lishi aniq.
or amali bajarilayotganda, agar birinchi shart True bo‘lsa, keyingi shartlarni tekshirish to‘xtatiladi, chunki natija baribir True bo‘ladi. Bu xususiyat backendda keraksiz og‘ir operatsiyalarni bajarmaslik uchun juda asqotadi.
Matnlarni taqqoslash: Alifbo tartibi
Pythonda matnlar ham taqqoslash operatorlari bilan solishtirilishi mumkin ("olma" < "shaftoli"). Bu solishtirish harflarning ASCII/Unicode jadvalidagi o‘rniga qarab amalga oshiriladi (alifbo bo‘yicha oldin keladigan so‘z kichik hisoblanadi). E'tibor bering, barcha katta harflar ("A") kichik harflardan ("a") oldin turadi, shuning uchun "B" < "a" ifodasi True qaytaradi!

Odatiy xatolar
Taqqoslash o‘rniga o‘zlashtirish qo‘yish: if x = 5 — bu jiddiy sintaksis xatosi (SyntaxError). To‘g‘risi: x == 5.
String ichida raqamni solishtirish: "10" > "2" kodi False qaytaradi! Chunki bu yerda sonlar emas, matnlar solishtiriladi va birinchi belgi "1" belgisi "2" dan kichik. Sonlarni solishtirishdan avval ularni int() toifasiga o‘tkazish kerak."""

# Atamalar:
"""
1.Ifoda (Expression)	Natija qaytaruvchi kod yozuvi (5 + 3, x > 10)
2.Operator	Amal bajaruvchi belgi (+, -, ==, and)
3.Operand	Operator qaysi qiymatlar ustida ishlayotgan bo‘lsa, o‘sha qiymatlar
4.Taqqoslash operatori	Qiymatlarni solishtirib bool qaytaruvchi operator (==, !=, <, >)
5.Mantiqiy operator	Shartlarni bog‘lovchi operatorlar (and, or, not)
6.A'zolik operatori	Elementning to‘plam ichida mavjudligini tekshiruvchi (in, not in)
7.Short-circuit	Shartning birinchi qismiga qarab tezkor xulosa chiqarish usuli
"""

# Bilasizmi Pythonda:
"""
Pythonda zanjirli taqqoslash mumkin: 10 < x < 20 deb yozish boshqa tillardagi 10 < x and x < 20 bilan bir xil va juda chiroyli o‘qiladi!
Boolean toifasidagi True son sifatida 1 ga, False esa 0 ga teng hisoblanadi. Masalan, True + True amali 2 qaytaradi!
in operatori backendda qidiruv, filtrlash va foydalanuvchi huquqlarini tekshirishda eng ko‘p qo‘llaniladigan kalit so‘zlardan biridir.
"""

# Operatorlar malumotlar ustida amal bajaruvchi belgilar bo‘lib, ular quyidagi toifalarga bo‘linadi:

# Taqqoslash operatorlari umumiy: ==, !=, <, >, <=, >=
# Doim mantiqiy natija qaytaradi: True yoki False

a = 10
b = 20
c = 5

# (=) o‘zlashtirish operatori, (==) taqqoslash operatori
print(a == b)  # False

# Taqqoslash operatorlari:
print(a < b)   # True
print(a > b)   # False
print(a <= b)  # True
print(a >= b)  # False

# ! va not operatorlari mantiqiy natijani teskarisiga aylantiradi
# Yani true bo‘lsa false, false bo‘lsa true qaytaradi
print(not (a < b))  # False
print(a != b)  # True 

# Mantiqiy operatorlar: and, or
# and operatori barcha shartlar rost bo‘lgandagina True beradi
num1 = 10
num2 = 20

# True qaytaradi, chunki num1 < num2 va num1 > 5 shartlari ham rost
print(True and True)  # True
print(num1 < num2 and num1 > 5)  # True

# False qaytaradi, chunki num1 > 15 sharti yolg‘on
print(True and False)  # False
print(num1 < num2 and num1 > 15)  # False

# or operatori esa kamida bitta shart rost bo‘lsa True beradi

# True qaytaradi, chunki num1 < num2 sharti rost
print(True or False)   # True
print(num1 < num2 or num1 > 15)  # True

# False qaytaradi, chunki num1 > 20 va num1 < 5 shartlari ham yolg‘on
print(False or False)   # False
print(num1 > 20 or num1 < 5)  # False

# In va not in operatorlari biror element to‘plam yoki matn ichida bor-yo‘qligini tekshiradi
fruit = "olma"

# True qaytaradi, chunki "o" harfi "olma" matnida mavjud
print("o" in fruit)  # True

# False qaytaradi, chunki "a" harfi "olma" matnida mavjud emas
print("a" not in fruit)  # False

# Ozingizni sinab ko‘rish uchun quyidagi masalalarni yeching va natijalarni ekranga chiqaring. Natijalarni print() 
# funksiyasi orqali chiqarishingiz mumkin.

# Uy-ishi.py faylda ishlab chiqishingiz mumkin.
# Oson daraja:

# 1------->>>
"""yomgir = True bo‘lsa, not yomgir nima natija berishini ekranga chiqaring va ma'nosini tushuntiring"""

# 2------->>>
"""matn = "Advanced Python Backend va DevOps kursi" berilgan. Matn ichida "Backend" so‘zi bor-yo‘qligini in orqali tekshirib konsolga chiqaring"""

# 3------->>>
"""x = 15, y = 10 berilgan. x > 10 and y < 20 ifodasi True yoki False natija berishini konsolga chiqaring"""
