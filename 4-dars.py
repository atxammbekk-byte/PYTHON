
#                    Iltimos ushbu matnni oqib chiqing song amallarni bajarishga harakat qiling!!!

# Dars xulosasi:
"""
Tarmoqlanuvchi algoritm — shartning rost (True) yoki yolg‘on (False) bo‘lishiga qarab dastur oqimini ikki yo‘ldan biriga yo‘naltiruvchi algoritm.
if — "agar" degani bo‘lib, shart rost bo‘lsa o‘ziga tegishli kod blokini ishga tushiradi.
else — "aks holda" degani bo‘lib, if sharti bajarilmagan barcha holatlarda ishga tushadi.
Har bir if va else qatori oxirida albatta ikki nuqta (:) qo‘yiladi.
Pythonda bloklar boshqa tillardagi kabi {} emas, balki chekinish (indentation - 4 ta probel) orqali belgilanadi.
son % 2 == 0 sharti orqali sonning juft yoki toqligi bir zumda aniqlanadi.
Shart operatori yordamida imtihon natijalari (o‘tdi/o‘tmadi), parollar va foydalanuvchi huquqlari tekshiriladi.
"""

# Qo'shimcha ma'lumotlar: ---------->>>>

"""Nega Pythonda qavslar emas, chekinish (indentation) ishlatiladi?
C++, Java, PHP va JavaScript kabi ko‘pgina tillarda kod bloklari jingalak qavslar { ... } ichiga olinadi. Gvido van Rossum Pythonni yaratayotganida dasturchilarning kodlari toza, tartibli va bir xil o‘qilishini ta'minlashni maqsad qilgan. Agar chekinish majburiy bo‘lmasa, ba'zi dasturchilar kodni chalkashtirib, bir qatorda yoki pala-partish yozib tashlashadi. Pythonda esa chekinish — tilning qat'iy qonunidir. Shuning uchun har qanday Python kodi kitob kabi chiroyli o‘qiladi.

Bitta if operatori (else bo‘lmasligi mumkinmi?)
Ha! Dasturlashda else bo‘lishi har doim ham shart emas. Ba'zan faqat biror holat sodir bo‘lgandagina amal bajarish kerak bo‘ladi:
"""

# Shart tekshiruvchi if va else operatorlari:

hisob = 100000
bonus = True


# birinchi if yoziladi:
# Agar bonus bo‘lsa, hisobga 20000 qo‘shiladi, aks holda hech narsa qilinmaydi:
if bonus:
    hisob += 20000

print(f"Jami mablag': {hisob}")
# Bu yerda agar bonus bo‘lmasa, hech narsa qilinmaydi va dastur to‘g‘ridan-to‘g‘ri keyingi qatorga o‘tib ketaveradi.

# Ichma-ich shartlar (Nested if)
# Bitta if blokining ichida yana boshqa bir if operatorini joylashtirish mumkin. Masalan, foydalanuvchi tizimga kirdi, 
# endi uning parolini tekshiramiz:

# Ichma-ich shartlar (Nested if) misoli:
login = "admin"
parol = "12345"

if login == "admin":
    if parol == "12345":
        print("Tizimga to'liq kirdingiz!")
    else:
        print("Parol noto'g'ri!")
else:
    print("Bunday foydalanuvchi topilmadi.")
    
# Ammo ichma-ich iflarni haddan tashqari ko‘paytirib yubormaslik tavsiya etiladi (kodni o‘qish qiyinlashadi).


"""
Odatiy xatolar
Ikki nuqtani unutish: if x > 0 → SyntaxError: expected ':'
Chekinish xatosi (IndentationError): if dan keyingi qatorni surmasdan yozish → IndentationError: expected an indented block after 'if' statement on line ...
Probel va Tablarni aralashtirish: Bir joyda Tab, boshqa joyda probel ishlatsangiz, TabError paydo bo‘lishi mumkin. VS Code muharriri odatda Tab bosilganda avtomatik 4 ta probel qo‘yadi."""

# Atamalar:
"""
1.Tarmoqlanish	Dasturning shartga qarab turli yo‘llar bo‘yicha ketishi
2.if	Shart rost bo‘lsa ishlovchi operator ("agar")
3.else	Shart yolg‘on bo‘lsa ishlovchi operator ("aks holda")
4.Indentation (Chekinish)	Kod blokini ko‘rsatish uchun satr boshidan 4 ta bo‘sh joy tashlash
5.IndentationError	Chekinish noto‘g‘ri qo‘yilganda chiqadigan sintaktik xatolik
6.Blok (Code block)	Bitta shart yoki funksiyaga tegishli bo‘lgan kodlar guruhi
7.Nested if	Bitta if ichida boshqa if joylashishi (ichma-ich shart)
8.Juft son	2 ga bo‘lganda qoldiq 0 bo‘ladigan son
"""

# Agar shartlar kopayib ketadigan bo‘lsa, shartlarni tekshirish uchun elif operatoridan foydalanish mumkin. Bu esa kodni 
# yanada o‘qilishi oson va chiroyli qiladi.

# misol
yosh = 6

if yosh < 7:
		print("Sizga kirish bepul!")
elif yosh < 18:
		print("Sizga kirish 10000 so‘m!")
elif yosh < 30:
		print("Sizga kirish 20000 so‘m!")
elif yosh < 50:
		print("Sizga kirish 15000 so‘m!")
else:
		print("Sizga kirish 5000 so‘m!")

# oylap koring qaysi javob chiqadi? 

# Ozingizni sinab ko‘rish uchun quyidagi masalalarni yeching va natijalarni ekranga chiqaring. Natijalarni print() 
# funksiyasi orqali chiqarishingiz mumkin.

# Uy-ishi.py faylda ishlab chiqishingiz mumkin.
# Oson daraja:

# 1------->>>
"""O‘quvchining to‘plagan bali ball = 72 ga teng. Agar ball 60 yoki undan katta bo‘lsa "O'tdi", aks holda "O'tmadi" deb chiqaruvchi dastur tuzing"""

# 2------->>>
"""son = 18 (son % 2 == 0) shartidan foydalanib, sonning juft yoki toqligini aniqlang va konsolga chiqaring."""

# 3------->>>
"""son = 15 (son % 3 == 0) shartidan foydalanib, sonning 3 ga bo‘linishini tekshiring va natijani konsolga chiqaring."""

# 4------->>>
"""num = 7 shu sonning toq yoki juft ekran chiqaruvchi dastur tuzing."""

# 5------->>>
"""num = 10 shu sonning 5 ga bo‘linishini tekshiring va natijani konsolga chiqaring."""

# Orta daraja:

# 1------->>>
"""Xarid narxi xarid = 85000 so‘m. Agar xarid 70 000 so‘mdan oshsa, mijozga bepul yetkazib berish xizmati taqdim etiladi ("Yetkazib berish bepul!"), aks holda 15 000 so‘m yetkazib berish haqi qo‘shiladi. Kutiladigan natija: Yetkazib berish bepul!"""

# 2------->>>
# Quyidagi codedani xatolikni togrlang va natijani konsolga chiqaring:

"""
yosh = 14
if yosh >= 16
print("Pasport olishingiz mumkin")
else
print("Hali erta")
"""

# 3------->>>
"""Noutbuk batareyasi quvvat = 15 foiz. Agar quvvat 20 foizdan kam bo‘lsa "DIQQAT: Zaryadlovchi moslamani ulang!", aks holda "Batareya yetarli" xabarini chiqaring. Kutiladigan natija: DIQQAT: Zaryadlovchi moslamani ulang!"""

# Qiyin daraja:

# 1------->>>
"""Serverga sekundiga tushayotgan so‘rovlar soni: rps = 1200 (requests per second). Agar so‘rovlar 1000 dan oshsa, tizim ikkinchi zaxira serverni yoqishi haqida xabar chiqarsin ("Zaxira serveri ishga tushirildi"), aks holda "Bitta server yuklamani ko'tarmoqda" deb chiqarsin. Kutiladigan natija: Zaxira serveri ishga tushirildi"""

# 2------->>>
"""Berilgan son n = 21. U 3 ga qoldiqsiz bo‘linishini (n % 3 == 0) tekshiruvchi va mos xabar chiqaruvchi dastur tuzing. Kutiladigan natija: 21 soni 3 ga qoldiqsiz bo'linadi"""