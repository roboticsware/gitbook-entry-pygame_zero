# 5.4 O'zingizga rasm chizish taxtasini yasang (Hodisa)

Endi jami 7 ta misoldan 4-sini ko'rib chiqish vaqti keldi. Kitobning yakuniga oz qoldi. Kod miqdori albatta avvalgidan ko'proq, biroq xavotirlanishga o'rin yo'q — qiyinchiliklar bilimni oshirishda ajoyib imkoniyatdir.

{% code lineNumbers="true" %}

```python
from pgzhelper import *

WIDTH = 960
HEIGHT = 540

pencil = Actor('pencil', (WIDTH / 2, HEIGHT / 2), anchor=('left', 'bottom'))
pencil.scale = 0.3
pencil.brush_init((WIDTH, HEIGHT), 5, 'blue')

eraser = Actor("eraser", (900, 50))
eraser.scale = 0.5

def draw():
    screen.fill('white')
    pencil.brush_draw()
    pencil.draw()
    eraser.draw()

def on_mouse_move(pos):
    pencil.left, pencil.bottom = pos

def on_mouse_down(pos):
    pencil.brush_start()

    if eraser.collidepoint(pos):
        pencil.brush_clear()

def on_mouse_up():
    pencil.brush_stop()
```

{% endcode %}

🔢 Avvalo 6-qatordagi qalam nomli Actor obyektini yaratuvchi kodni ko'rib chiqamiz. Obyektning markaziy nuqtasi (anchor) nima uchun `('left', 'bottom')` qilib belgilangani Entry blokli kodlashdagi sabab bilan bir xil. Ekranda chiziladigan cho'tka izi qalamning tanasidan emas, balki uning uchidan boshlab chizilishi tabiiy ko'rinadi.

<figure><img src="../.gitbook/assets/image (1) (1).png" alt=""><figcaption></figcaption></figure>

🔢 15~18-qatorlardagi **draw** kolbek funksiyasi faqat sof chizish vazifasini bajaradi: fon oq rang bilan to'ldiriladi, so'ngra qalamning chizgan izi (`pencil.brush_draw()`), qalam obyekti (`pencil.draw()`) va o'chirgich (`eraser.draw()`) chiziladi. Obyektlarni to'g'ri tartibda chizish muhim, aks holda chizilgan chiziqlar qalam ustiga chiqib qolishi mumkin.

🔢 20-21-qatorlardagi **on_mouse_move** kolbek funksiyasi sichqoncha harakatlanganda qalam obyektining joylashuvini real vaqtda sichqoncha ko'rsatkichi bilan tenglashtirish vazifasini bajaradi. 21-qatordagi sintaksis biroz noodatiy tuyulishi mumkin, chunki **"pos" bitta qiymatga o'xshasa-da, aslida (x, y) koordinatalarini o'z ichiga olgan o'zgarmas ro'yxat (Tuple) hisoblanadi.**

**O'zgarmas ro'yxat (Tupl)**

Tupl biz allaqachon tanish bo'lgan [ro'yxat (list)](https://roboticsware.gitbook.io/entry-python/boshlash/ruyxat) ma'lumotlar turiga juda o'xshaydi. Tashqi farqi shundaki, ro'yxatning to'rtburchak qavslari `[]` o'rniga oddiy qavslar `()` ishlatiladi:

> **tupl_nomi = (qiymat1, qiymat2, ...)**

**Biroq ro'yxat va tupl o'rtasidagi asosiy farq qiymatni keyinchalik o'zgartirish mumkin yoki yo'qligidadir.** Tupl faqat o'qish uchun mo'ljallangan (read-only) bo'lib, uning qiymatini keyinchalik o'zgartirib bo'lmaydi. Bu dasturlash jarayonida dastlabki muhim qiymatlarning tasodifan o'zgarib ketishidan himoya qiladi.

Shunday qilib, 21-qator sintaksisi `pos` tuplidan x koordinatasini olib `pencil.left`ga, y koordinatasini esa `pencil.bottom`ga bir vaqtning o'zida saqlaydi.

🔢 23-qatordagi **on_mouse_down** kolbek funksiyasi sichqoncha tugmasi bosilgan onda avtomatik chaqiriladi. Sichqoncha tugmasi bosilganda 24-qatordagi **`pencil.brush_start()`** chaqirilib chiziq chizish boshlanadi. 26-qatorda esa sichqoncha bosilgan nuqta (`pos`) o'chirgich maydoniga tekkanligi yengil va tezkor **`eraser.collidepoint(pos)`** orqali tekshiriladi va agar o'chirgich bosilgan bo'lsa, **`pencil.brush_clear()`** yordamida shu paytgacha chizilgan barcha rasmlar toza qilib o'chiriladi.

🔢 Nihoyat, 29-qatordagi **on_mouse_up** kolbek funksiyasi sichqoncha tugmasi qo'yib yuborilgan paytda chaqiriladi. 30-qatorda **`pencil.brush_stop()`** chaqirilib chizish to'xtatiladi, shu sababli sichqoncha bosilmagan holda harakatlanganda chiziq chizilmaydi.

Dastlab kod hajmi kattadek ko'ringan bo'lsa-da, uni tahlil qilgach, mantiqan juda sodda va tushunarli ekaniga amin bo'ldik. Rasm chizish taxtasining natijasini ko'rib chiqib, bobni yakunlaymiz.

<figure><img src="../.gitbook/assets/image (2).gif" alt=""><figcaption></figcaption></figure>
