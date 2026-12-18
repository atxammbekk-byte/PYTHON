
#                        Iltimos ushbu matnni oqib chiqing song amallarni bajarishga harakat qiling!!!

# Dars xulosasi:
"""
elif — inglizcha else if ("aks holda agar") so‘zlarining qisqartmasi bo‘lib, 3 va undan ortiq tanlovlar mavjud bo‘lganda ishlatiladi.
Dastur shartlarni yuqoridan pastga qarab tekshiradi: birinchi to‘g‘ri kelgan (True) shart bajariladi va qolgan barcha elif hamda else bloklari tashlab ketiladi.
if - elif - else zanjirida else har doim eng oxirida turadi va oldingi hech qaysi shart bajarilmaganda ishga tushadi.
Rasmiy dasturimizdagi muhim topshiriqlar: sonning ishorasini aniqlash, ikki sondan kattasini topish, yosh toifasi va ob-havo harorati tavsiyalari.
Boshlang‘ich dasturchilar eng ko‘p yo‘l qo‘yadigan 3 ta xato: = va == ni adashtirish, : ni unutish hamda noto‘g‘ri chekinish (indentation).
"""

# Qo'shimcha ma'lumotlar: ---------->>>>

# Nega ko‘p if emas, aynan if-elif-else?
# Faraz qiling, bizda 4 ta alohida if yozilgan:

ball = 30

# Yomon usul (4 ta if)
if ball >= 86:
    baho = 5
if ball >= 71:
    baho = 4
if ball >= 56:
    baho = 3

"""    
Agar ball = 90 bo‘lsa, dastur birinchi shartni tekshiradi (baho = 5), keyin ikkinchi shartni tekshiradi (90 >= 71 ham True, shuning uchun baho = 4 bo‘lib qoladi!), keyin uchinchi shartni tekshiradi va oxirida baho = 3 bo‘lib chiqadi! Bu jiddiy mantiqiy xatodir. elif ishlatilganda esa, birinchi to‘g‘ri shart bajarilishi bilan qolganlari tekshirilmaydi:
"""

# To'g'ri usul (if-elif-else)
if ball >= 86:
    baho = 5
elif ball >= 71:
    baho = 4
elif ball >= 56:
    baho = 3
else:
    baho = 2


# input() funksiyasi bilan konsoldan ma'lumot olish
# Malumotni str (string) qilip olish:
malumot1 = input("Gap yozing: ")
print(type(malumot1))

# Malumotni int (number) qilip olish:
malumot2 = int(input("Son kiriting: "))
print(type(malumot2))

"""Haqiqiy backend dasturlarida ma'lumotlar foydalanuvchidan qabul qilinadi. Pythonda buning uchun input() funksiyasi ishlatiladi. Diqqat! input() har doim ma'lumotni matn (str) ko‘rinishida qabul qiladi. Shu sababli sonli shartlarda uni albatta int() ga o‘tkazish kerak:"""

# Odatiy xatolar------>>>

"""Taqqoslashda bitta tenglik qo‘yish: if ball = 60: → SyntaxError: cannot assign to comparison
Shartlar tartibini adashtirish: Agar eng kichik shartni tepaga qo‘ysangiz (masalan, if ball >= 56: ni eng birinchi yozsangiz), 90 olgan talabaga ham 3 baho qo‘yilib ketadi. Shartlar har doim qat'iy mantiqiy tartibda yozilishi lozim!"""

