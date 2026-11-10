# 5.6 Xazina sandig'ini ochish uchun parolni kiriting (Kiritish/Chiqarish)

Biz o'tgan boblarda sichqoncha orqali kiritish (bosish, sudrab olib borish va hk) haqida yetarlicha tajriba orttirdik. Bu bobda mavzuga mos ravishda klaviatura orqali kiritishni birinchi marta ko'rib chiqamiz va o'yin qiziqarliroq bo'lishi uchun ovoz effektlari fayllaridan foydalanib ovoz chiqarishni ham o'rganamiz.

Ma'lumot uchun: Entryda klaviaturadan kiritish alohida kiritish oynasi orqali butun matn kiritilib, so'ng Enter tugmasini bosish orqali yakunlanar edi. Pygame Zeroda esa klaviaturaning har bir tugmasi bosilganda (hodisa sodir bo'lganda) chaqiriladigan kolbek funksiyasi orqali kiritilgan belgilar darhol yig'ib boriladi, ya'ni [hodisalarga asoslangan paradigma (Event-driven paradigm)](https://roboticsware.gitbook.io/entry-python/dasturlash_paradigma/event-driven) asosida ishlaydi.

Siz avvalgi 5 ta misolni muvaffaqiyatli bajarganingiz sababli, endi sizni Pygame Zeroda yangi boshlovchi deb atab bo'lmaydi. Qolgan 2 ta misolda avvalo kodning tushuntirishlarini ko'rishdan oldin butun kodni ko'zdan kechirib, o'zingiz tushunishga harakat qiling, so'ngra tushuntirishlarni o'qing. Bunday o'rganish sizning dasturlash ko'nikmalaringizni yanada rivojlantiradi.

{% code lineNumbers="true" %}
```python
from pgzhelper import *

WIDTH = 960
HEIGHT = 540

treasure = Actor("treasure_box", (WIDTH / 2, HEIGHT / 2))
treasure.images = ["treasure_box", "treasure_box_o"]

input_text = ""
guide_text = "Please input a password."
input_done = False

input_rect = Rect(350, 450, 200, 50)
guide_rect = Rect(300, 50, 400, 50)
password = "1234"

def draw():
    screen.blit("desert", (0, 0))
    treasure.draw()

    screen.draw.filled_rect(guide_rect, 'black')
    screen.draw.textbox(guide_text, guide_rect)

    screen.draw.filled_rect(input_rect, "pink")
    screen.draw.textbox(input_text, input_rect)

def on_key_down(key, unicode):
    global input_text, guide_text, input_done

    if input_done:
        return

    if key == keys.RETURN:
        input_done = True
        if input_text == password:
            guide_text = "You got it!"
            treasure.image = "treasure_box_o"
            sounds.cheer.play()
        else:
            guide_text = "You failed!"
            sounds.warning.play()

        clock.schedule(game.exit, 3)

    elif key == keys.BACKSPACE:
        input_text = input_text[:-1]
    else:
        input_text += unicode
```
{% endcode %}

🔢 Avvalo ushbu kodda ishlatilgan **Rect** haqida bilib olaylik. Katta harf bilan boshlanganidan Rect obyekt (klass) ekanini tushunish mumkin. **Rect — bu Rectangle (to'rtburchak) so'zining qisqartmasi bo'lib, to'rtburchak shaklidagi maydonni ifodalovchi obyekt** hisoblanadi. O'yin sahnasidagi aksariyat elementlar to'rtburchak shaklga ega bo'lgani sababli Rect juda keng qo'llaniladi. Uni yaratish uchun 4 ta qiymat (`left`, `top`, `width`, `height`) kerak: oldingi ikki qiymat (`left`, `top`) to'rtburchakning ekrandagi yuqori chap burchak boshlang'ich koordinatasi, oxirgi ikki qiymat (`width`, `height`) esa uning kengligi va balandligidir.

<figure><img src="../.gitbook/assets/image (3).avif" alt="" width="375"><figcaption></figcaption></figure>

Ushbu misolda foydalanuvchi bilan matn orqali muloqot bor: xazina sandig'ini ochish uchun parol kiritish talab qilinadi va kiritilgan parol to'g'ri yoki noto'g'riligiga qarab natija ovoz va matn bilan ko'rsatiladi. Shunday qilib, bu yerda ikkita Rect kerak: biri foydalanuvchidan parolni qabul qiluvchi to'rtburchakli kiritish maydoni (**input_rect**), ikkinchisi esa yo'riqnoma yoki natijani ko'rsatuvchi matn maydoni (**guide_rect**).

🔢 11-qatordagi **input_done** o'zgaruvchisi bayroqcha (flag) o'zgaruvchisi bo'lib, `True` yoki `False` mantiqiy qiymatini saqlaydi. Enter tugmasi bosilgan yoki bosilmaganligini aniqlash uchun ishlatiladi.

🔢 21~26-qatorlardagi **draw** funksiyasida **screen.draw.textbox** metodi ishlatilgan. Avval ko'rganimiz `screen.draw.text` metodidan farqi shundaki, `textbox` metodida chiqarish maydoni sifatida Rect uzatiladi. Agar Rect bilan belgilansa, matn o'sha maydondan chiqib ketmasdan maksimal mos o'lchamda chiziladi.

Shuningdek, **screen.draw.filled_rect** orqali to'rtburchakka fon rangi berilib, avvalgi kadrda yozilgan matn usti toza yopiladi va yangi matn aniq ko'rinadi. Ekranda ko'rsatiladigan yo'riqnoma matni **guide_text** o'zgaruvchisida saqlanadi va dastlab `"Please input a password."` qiymatida bo'ladi.

🔢 Endi Enter tugmasi (`keys.RETURN`) bosilgan paytdagi jarayonni ko'rib chiqaylik.
Parolni tekshirish, ovoz chiqarish va sandiqni ochish har bir kadrda takrorlanadigan ish emas, balki **Enter bosilgan aynan o'sha onda faqat bir marta bajarilishi kerak bo'lgan hodisa**dir.

Enter tugmasi bosilganda kiritilgan parol to'g'ri parol (`"1234"`) bilan solishtiriladi:

- **To'g'ri bo'lsa**: yo'riqnoma matni `"You got it!"`ga o'zgartiriladi, **`treasure.image = "treasure_box_o"`** orqali xazina sandig'i ochilgan tasvirga almashtiriladi va **`sounds.cheer.play()`** orqali quvonchli olqish ovozi yangraydi.
- **Noto'g'ri bo'lsa**: yo'riqnoma matni `"You failed!"`ga o'zgartiriladi va **`sounds.warning.play()`** orqali ogohlantiruvchi xato ovozi yangraydi.

O'yinda ovoz effektlaridan foydalanish o'yin zavqini oshirishda juda muhim. Foydalanish juda oson bo'lib, **`sounds.ovoz_fayl_nomi.play()`** shaklida chaqiriladi. Ovoz fayli oldindan `sounds` papkasida saqlangan bo'lishi kerak va Pygame Zero **wav hamda ogg formatlari**ni qo'llab-quvvatlaydi.

🔢 Nihoyat, 44-qatorga e'tibor qaratamiz:

```python
clock.schedule(game.exit, 3)
```

1.4 bo'limda o'rgangan soat yordamchisi (**clock**) yana yordamga keladi! Foydalanuvchi g'alaba yoki xato natijasi va ovoz effektini bemalol ko'rib eshitishi uchun soat yordamchisiga **3 soniyadan keyin o'yinni xavfsiz tugatishni (`game.exit`)** topshiramiz. Shu tarzda ekran birdaniga o'chib qolmasdan, o'yin silliq va ravon yakunlanadi.

Shuningdek, 30-qatordagi `if input_done: return` kodi agar foydalanuvchi Enter tugmasini bosib natija chiqqan bo'lsa, klaviaturani qayta bosganda ortiqcha belgilar yozilmasligini ta'minlaydi.

🔢 Klaviatura tugmasi bosilganda **on_key_down** kolbek funksiyasiga `key` va `unicode` argumentlari uzatiladi. `key` bosilgan maxsus tugmani (Enter, Backspace kabi) aniqlashda, `unicode` esa harf yoki son belgilarini olishda ishlatiladi. 48-qatordagi `input_text += unicode` kiritilgan harflarni **input_text** matniga qo'shib boradi.

Agar foydalanuvchi adashib yozgan bo'lsa, **Backspace** tugmasi orqali oxirgi belgini o'chirish imkoniyati 46-qatordagi **`input_text = input_text[:-1]`** orqali amalga oshirilgan. Bu Python tilining qulay **kesish (slicing)** sintaksisidir. `-1` qiymati matnning eng oxirgi belgisidan tashqari qolgan barcha belgilarni qaytarib beradi, natijada oxirgi belgi o'chirilgandek taassurot qoldiradi.

6-misolning natijasini ko'rib chiqib, kitobning so'nggi 7-misoliga o'tamiz.

<figure><img src="../.gitbook/assets/ezgif-6-731cb19a92.gif" alt=""><figcaption></figcaption></figure>
