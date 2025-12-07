#7-misol
i = int(input("Xarid summasini kiriting: "))

if i < 1000000:
    print("20% chegirma bor, tabriklaymiz")
elif 500000 < i < 1000000:
    print("10% chegirma bor, tabriklaymiz")
elif 100000 < i < 500000:
    print("5% chegirma bor, tabriklaymiz")
elif i > 100000:
    print("Chegirma yo'q")

#8-misol
i = int(input("soatni kiriting: "))

if 6 < i < 12:
    print("Ertalab ,kofe iching!")
elif 12 < i < 18:
    print("Tushlik vaqti")
elif 18 < i < 23:
    print("Kechki ovqat va dam olish")
elif 23 < i < 6:
    print("Uxlash vaqti")

#9-misol
i = int(input("telefon foizini kiriting: "))

if i > 80:
    print("Batareya yahshi holatda!")
elif 50 < i < 80:
    print("Bataerya o'rtach holda extiyot bo'ling: ")
elif 20 < i < 50:
    print("Batareya kam zaryad qiling:")
elif i < 20:
    print("Batareya juda kam darhol qiling")
