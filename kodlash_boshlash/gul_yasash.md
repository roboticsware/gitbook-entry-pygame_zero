# 5.2 Bitta gulbargdan gul yasash (Takrorlash)

Ushbu bob "**takrorlash**" boshqaruv tuzilmasini o'rganish uchun Entry boshlang'ich kitobining ikkinchi misolidir. Oldingi bobda biz allaqachon Pygame Zero tomonidan taqdim etilgan obyektlardan foydalangan holda kodlashning asosiy va muhim mazmunini o'zlashtirib olganimiz sababli, qolgan misollarning kodlanishini tushunish qiyin bo'lmaydi. Shuning uchun mavjud tarkibni takrorlamasdan, faqat yangi paydo bo'lgan kodlarga e'tibor qaratamiz.

{% code lineNumbers="true" %}

```python
from pgzhelper import *

WIDTH = 480
HEIGHT = 270

leaf = Actor('pink_leaf', (WIDTH / 2, HEIGHT / 2), anchor=('middle', 'bottom'))
leaf.scale = 0.5

count = 0

def add_leaf():
    global count
    if count < 6:
        count += 1
    else:
        clock.unschedule(add_leaf)

clock.schedule_interval(add_leaf, 0.5)

def draw():
    for i in range(count):
        leaf.angle = i * 60
        leaf.draw()
```

{% endcode %}

Yangi paydo bo'lgan kodlarni birma-bir ko'rib chiqamiz:

🔢 Avvalo 6-qatorda avval Actor obyektini yaratishda ishlatilmagan **anchor** xususiyati paydo bo'ldi. Anchor so'zining lug'aviy ma'nosi kemani mahkamlash uchun tashlanadigan "langar"ni anglatadi va shu ma'no orqali uning vazifasini taxmin qilish mumkin. Ya'ni, **bu har bir obyektning markaziy nuqtasi bo'lib, biz buni Entry blokli kodlashda ham ishlatgan edik, Pygame Zeroda esa bu anchor deb ataladi.**

Entryda ham shunday bo'lgani kabi, **standart holatda Actor obyektining anchor qiymati tasvirning qoq markazida (center) bo'ladi.** Biz ehtiyojga qarab obyektning markaziy nuqtasini quyidagi rasmda ko'rsatilganidek obyektning pastki o'rtasiga (middle-bottom yoki bottom-middle) ko'chirishimiz mumkin. Bunday holda, Actor obyektini yaratishda uning anchor xususiyatiga **anchor=('middle', 'bottom')** qiymatini berish kifoya.

Nega bu misolda markaziy nuqta gulbargning o'rtasida emas, balki uning pastki chetiga ko'chirilishi kerakligini Entry blokli kodlash amaliyotida tushungan bo'lsangiz kerak. Gulbarg o'zining qaysi nuqtasi atrofida doira bo'ylab aylanib to'liq gul hosil qilishiga qarab markaziy nuqtani qayta belgilash zarur bo'ladi.

<figure><img src="../.gitbook/assets/image (5).png" alt=""><figcaption></figcaption></figure>

🔢 9-qatorda **count = 0** nomli yangi o'zgaruvchi paydo bo'ldi. U ekranda ayni paytda nechta gulbarg chizilishini eslab turuvchi o'zgaruvchidir.
Bu o'zgaruvchining joylashuviga e'tibor bersangiz, u funksiya ichki qamrovida (mahalliy, local) emas, balki funksiyalardan tashqarida e'lon qilinganini ko'rasiz. Nima uchun u funksiya ichida emas, tashqarisida joylashgan?
**Bu o'zgaruvchining qamrov sohasi (Scope) qoidasiga bog'liq bo'lib, faqat ma'lum bir funksiya ichida ishlatiladigan o'zgaruvchilar funksiya ichida (mahalliy o'zgaruvchi) yaratiladi, ammo bir nechta funksiyalar bo'ylab umumiy almashinishi kerak bo'lgan o'zgaruvchilar funksiyalardan tashqarida e'lon qilinadi. Bunday barcha uchun umumiy bo'lgan o'zgaruvchi global (global) o'zgaruvchi deb ataladi.**

Endi 11~16-qatorlardagi `add_leaf` funksiyasi ichini ko'rib chiqamiz.
**Funksiya tashqarisidagi global o'zgaruvchining qiymatini funksiya ichida shunchaki o'qib olishda hech qanday muammo bo'lmaydi. Ammo agar ushbu o'zgaruvchi qiymatini funksiya ichida o'zgartirmoqchi bo'lsak (`count += 1`), Pythonda albatta o'sha o'zgaruvchi nomi oldiga `global` kalit so'zini qo'yish kerak!** 12-qatordagi **`global count`** Pythonga: _"Ushbu funksiya ichida o'zgartiriladigan count — bu yangi o'zgaruvchi emas, balki tashqarida e'lon qilingan o'sha global count o'zgaruvchisidir!"_ deb aniq bildiradi.

{% hint style="info" %}
_E'tibor bering, **Python sintaksisining qat'iy talab qilmaslik erkinligi ham afzallik, ham kamchilik bo'lishi mumkin**. Agar global kalit so'zini yozmasdan ishga tushirsangiz ham dastur avvaliga xatosiz ishlayveradi, lekin aynan o'zgaruvchi qiymatini o'zgartirishga uringan onda xatolik yuz beradi. Shuning uchun **funksiya ichida tashqi o'zgaruvchi qiymatini o'zgartirganda har doim `global` e'lonini unutmaslikka diqqat qiling.**_
{% endhint %}

🔢 18-qatorda 1.4 bo'limda tanishgan soat yordamchisi (`clock`) yana paydo bo'ladi. 1.4 bo'limdagi `clock.schedule` ma'lum vaqtdan keyin faqat bir marta chaqirish bo'lsa, bu yerda ishlatilgan **`clock.schedule_interval(add_leaf, 0.5)`** funksiyasi soat yordamchisidan **har 0.5 soniyada muntazam takroriy ravishda** `add_leaf` funksiyasini chaqirib turishni so'raydi.
Albatta, u ekranni to'xtatmaydigan **no-bloklovchi (Non-blocking)** usulda ishlagani uchun o'yin sikliga hech qanday xalaqit bermaydi! 6 ta gulbarg to'liq ochilgach, 16-qatordagi **`clock.unschedule(add_leaf)`** orqali soat yordamchisining takroriy chaqiruvi to'xtatiladi.

🔢 Nihoyat, 20~23-qatorlardagi **`draw`** funksiyasini ko'raylik.
Ushbu bo'limning asosiy o'rganish mavzusi bo'lgan **`for` takrorlash sikli** ishlatildi. `for i in range(count):` orqali ayni paytda ochilgan gulbarglar sonicha (`count`) takrorlanib gulbarglar chiziladi.
Bu yerda Actor obyektining **`angle`** xususiyati ishlatiladi, u obyektni ma'lum burchak ostida aylantirish xususiyatidir. Har bir gulbarg qo'shilganda `0 * 60 = 0 daraja`, `1 * 60 = 60 daraja`, `2 * 60 = 120 daraja` ... tarzda 60 daraja burilgan holatda chizilib, yakunda aylanma (360 daraja) to'liq gul hosil bo'ladi.

<figure><img src="../.gitbook/assets/image (4).avif" alt="" width="563"><figcaption></figcaption></figure>

Shu tarzda no-bloklovchi (non-blocking) usulda kodlasak, ekran to'xtab qolmasdan yoki qotmasdan, har 0.5 soniyada mayinlik bilan bittadan gulbarg ochilib boradigan chiroyli animatsiya hosil bo'ladi!

<figure><img src="../.gitbook/assets/imagegg.gif" alt=""><figcaption></figcaption></figure>
