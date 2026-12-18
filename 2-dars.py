
#                    Iltimos ushbu matnni oqib chiqing song amallarni bajarishga harakat qiling!!!


"""Dars xulosasi

Kompyuter xotirasidagi ma'lumotlar turli toifalarga bo‘linadi: matn (str), butun son (int), kasr son (float), mantiqiy (bool).
Har qanday qiymatning turini tekshirish uchun type() funksiyasidan foydalaniladi.
Oddiy bo‘lish (/) natijasi Python-da har doim kasr son (float) bo‘ladi (masalan, 8 / 2 = 4.0).
Butun bo‘lish (//) bo‘linmaning faqat butun qismini ajratib oladi (91 // 2 = 45).
Qoldiqni topish (%) bo‘lishdan ortib qolgan qoldiqni beradi (8 % 3 = 2).
Darajaga oshirish uchun ikkita yulduzcha (**) ishlatiladi (2 ** 3 = 8).
Amallarning bajarilish tartibini boshqarish uchun qavslardan ( ... ) foydalaniladi."""

# Qo'shimcha ma'lumotlar: ---------->>>>

"""
Nega oddiy bo‘lish (/) har doim float qaytaradi?
Ko‘pgina boshqa dasturlash tillarida (C, Java) ikkita butun sonni bo‘lsangiz, natija ham butun son bo‘lib qoladi va kasr qismi yo‘qoladi (7 / 2 = 3 bo‘lib qolishi mumkin). Python 3 dasturchilarni kutilmagan xatolardan asrash uchun oddiy bo‘lishda (/) har doim aniq kasr son (float) qaytarish qoidasini kiritgan: 7 / 2 = 3.5. Agar sizga faqat butun qism kerak bo‘lsa, maxsus // operatoridan foydalanasiz.

Qoldiqli bo‘lish (%) amaliyotda nima uchun kerak?
Qoldiq amali backend dasturlashda juda ko‘p amaliy vazifalarni hal qiladi:

Juft va toqlikni aniqlash: Har qanday sonni 2 ga bo‘lgandagi qoldiq 0 bo‘lsa juft, 1 bo‘lsa toq (n % 2).
Vaqt va o‘lchov birliklarini ajratish: Masalan, 125 sekundni daqiqa va sekundga ajratish: daqiqa = 125 // 60 (2 daqiqa), sekund = 125 % 60 (5 sekund).
Sahifalash (Pagination): Foydalanuvchilarga ma'lumotlarni 10 tadan qilib ko‘rsatishda sahifalar sonini hisoblash.
Mantiqiy toifa (bool) haqida
bool toifasi ingliz matematigi Jorj Bul (George Boole) sharafiga nomlangan. Unda bor-yo‘g‘i ikkita qiymat mavjud: True (rost) va False (yolg‘on). E'tibor bering, Python-da ular katta harf bilan boshlanadi. Agar kichik harf bilan true deb yozsangiz, xatolik yuz beradi.

Odatiy xatolar
Nolga bo‘lish xatosi: 10 / 0 yoki 10 // 0 — bu ZeroDivisionError: division by zero xatosiga olib keladi. Kompyuterda nolga bo‘lish mumkin emas!
Vergul va nuqta adashishi: Kasr sonlar vergul bilan emas, nuqta bilan yoziladi: 3.14 (to‘g‘ri), 3,14 (xato, bu kortej deb tushuniladi).
Toifalarni aralashtirish: Matn va sonni to‘g‘ridan-to‘g‘ri qo‘shib bo‘lmaydi: "Yoshim: " + 15 xato beradi (TypeError)."""


# Oddiy hisoblash: ------->>>>

yigindi = 5 + 5
ayirma = 10 - 7
kopaytma = 3 * 4
bolinma = 8 / 2

# Oddiy bo‘lish (/) har doim float qaytaradi:
num1 = 7
num2 = 2

print(num1 / num2)  # 3.5

# Butun bo‘lish (//) faqat butun qismini oladi:
print(num1 // num2)  # 3

# Qoldiqni topish (%):
print(num1 % num2)  # 1

# Darajaga oshirish (**):
print(num1**2)  # 49
print(num2**3)  # 8

# Misal uchun, 125 sekundni daqiqa va sekundga ajratish:
total_seconds = 125
minutes = total_seconds // 60  # 2 daqiqa
seconds = total_seconds % 60  # 5 sekund

# Ozingizni sinab ko‘rish uchun quyidagi masalalarni yeching va natijalarni ekranga chiqaring. Natijalarni print() funksiyasi orqali chiqarishingiz mumkin.

# Oson daraja:

# 1------->>>
"""91 ni 2 ga bo‘lgandagi butun qism va qoldiqni toping."""
# javob:

# 2------->>> 
"""8 ni 3 ga bo‘lgandagi butun qism va qoldiqni toping."""
# javob:

# 3------->>>
"""10 ni 0 ga bo‘lishga harakat qiling va xatolikni kuzating."""
# javob:

# 4------->>>
"""3.14 va 2.71 ni qo‘shing va natijani ekranga chiqaring."""
# javob:

# 5------->>> 
"""5 ni 3 ga bo‘lgandagi natijani oddiy bo‘lish (/) va butun bo‘lish (//) orqali hisoblang va farqni tushuntiring."""
# javob:

# Orta daraja:

# 1------->>>
"""29 sonini 4 ga bo‘lgandagi qoldiqni % operatori orqali hisoblang va natijani quyidagicha chiqaring: 29 ni 4 ga bo'lganda qoldiq: ...Kutiladigan natija: 29 ni 4 ga bo'lganda qoldiq: 1"""
# javob:

# 2------->>>
"""100 sonini 3 ga bo‘lgandagi butun qism va qoldiqni hisoblang va natijani quyidagicha chiqaring: 100 ni 3 ga bo'lganda butun qism: ... va qoldiq: ...Kutiladigan natija: 100 ni 3 ga bo'lganda butun qism: 33 va qoldiq: 1"""
# javob:

# 3------->>>
"""7 sonini 2 ga bo‘lgandagi natijani oddiy bo‘lish (/) va butun bo‘lish (//) orqali hisoblang va farqni tushuntiring. Natijani quyidagicha chiqaring: 7 ni 2 ga bo'lganda oddiy bo'lish: ... va butun bo'lish: ...Kutiladigan natija: 7 ni 2 ga bo'lganda oddiy bo'lish: 3.5 va butun bo'lish: 3"""
# javob:


# Qiyin daraja:

# 1------->>>
"""Xaridor narxi 64 000 so‘mlik mahsulot sotib oldi va kassaga 100 000 so‘m berdi. Qaytim summasini hisoblang hamda uni 10 000 so‘mlik va 1 000 so‘mlik pullarga ajrating."""
# javob:

# 2------->>> 
"""1 dan 100 gacha bo‘lgan sonlarning yig‘indisini hisoblang va natijani ekranga chiqaring. Kutiladigan natija: 5050"""
# javob:
