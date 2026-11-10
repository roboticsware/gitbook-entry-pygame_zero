# 5.7 Ko'rsichqon o'yini yasash (Jamlash)

Va nihoyat, ushbu kitobning so'nggi misoliga yetib kelganingiz bilan sizni tabriklayman. Oldingi misollarni muvaffaqiyatli o'zlashtirib shu bosqichga yetib kelgan bo'lsangiz, Python dasturlashning zavqini ham asta-sekin his qila boshlagan bo'lsangiz kerak. Matnli kodlash kutilganidek juda qiyin yoki zerikarli emasligiga ishonamiz. Agar shunday bo'lsa, siz ushbu kitobning asosiy maqsadi bo'lgan matnli dasturlash olamiga kirish vazifasini to'liq bajardingiz deb hisoblasangiz bo'ladi.

So'nggi misol hozirgacha ko'rilgan barcha mavzularning umumiy jamlanmasi bo'lib, oldingilariga qaraganda biroz murakkabroq. Ammo shoshmasdan, bosqichma-bosqich tushunib borsangiz, buni ham osonlik bilan o'zlashtirasiz.

{% code lineNumbers="true" %}
```python
from pgzhelper import *
import random

WIDTH = 960
HEIGHT = 540

hammer = Actor('toy_hammer', (WIDTH / 2, HEIGHT / 2))
hammer.scale = 0.5
hammer.angle = 40

score = 0
hammer_pressed = False

GAP_FROM_SCR = 50
moles = []
for _ in range(6):
    mole = Actor('mole')
    mole.scale = 0.5
    mole.anchor = ('left', 'top')
    x = random.randint(GAP_FROM_SCR, WIDTH - mole.width - GAP_FROM_SCR)
    y = random.randint(GAP_FROM_SCR, HEIGHT - mole.height - GAP_FROM_SCR)
    mole.pos = (x, y)
    mole.visible = False
    moles.append(mole)

def draw():
    screen.blit('field', (0, 0))

    for mole in moles:
        if mole.visible:
            mole.draw()

    hammer.draw()
    screen.draw.text('Score: ' + str(score), (20, 20), color='black')

def update():
    global score

    if random.randint(0, 10) == 0 and len(moles) > 0:
        mole = random.choice(moles)
        mole.visible = not mole.visible

    if hammer_pressed:
        for mole in moles:
            if mole.visible and mole.collide_pixel(hammer):
                sounds.toi.play()
                moles.remove(mole)
                score += 1
                if len(moles) == 0:
                    clock.schedule(game.exit, 2)
                break

def on_mouse_move(pos):
    hammer.pos = pos

def on_mouse_down():
    global hammer_pressed
    animate(hammer, angle=75, tween='accelerate', duration=0.1, on_finished=animation_done)
    hammer_pressed = True

def animation_done():
    global hammer_pressed
    animate(hammer, angle=40, tween='accelerate', duration=0.1)
    hammer_pressed = False
```
{% endcode %}

🔢 Entry versiyasidagi ko'rsichqonlarni tutish o'yinidan farqli jihati shundaki, Entry versiyasida ko'rsichqonlarning joylashuvi o'zgarmas edi, Pygame Zero versiyasida esa ko'rsichqonlar boshlang'ich holatda tasodifiy (random) tarzda joylashtiriladi.

Tasodifiy sonlardan foydalanish uchun 2-qatorda Pythonning standart **random** moduli import qilinmoqda. 14\~24-qatorlardagi kodlar ekranda tasodifiy joylashtiriladigan jami 6 ta ko'rsichqon Actor obyektini yaratadi va ularni **moles** ro'yxatida saqlaydi.

19-20-qatorlarda ishlatilgan **randint** metodi belgilangan oraliqdan tasodifiy butun son tanlovchi funksiyadir. Bu yerda **GAP\_FROM\_SCR** nomi bilan 50 piksellik hoshiya (margin) ishlatilmoqda. Agar ko'rsichqonlar ekran chetiga juda yaqin joylashsa, ularning tasviri ekrandan chiqib kesilib qolmasligi uchun ekrandan 50 piksel ichkariroqda joylashtiriladi.

22-qatorda **visible** (ko'rinish) nomli yangi xususiyat ishlatilgan. Aslida bu Actor obyektida oldindan mavjud bo'lmagan xususiyatdir. O'yinda ko'rsichqon ekranda ko'rinyaptimi yoki yer tagida yashiringanmi ekanini bildirish uchun biz o'zimiz yangi xususiyat qo'shib oldik. Shunday qilib, Pythonda kerak bo'lsa obyektlarga o'zingiz istagan yangi xususiyatlarni osongina qo'shishingiz mumkin.

🔢 26\~34-qatorlardagi **draw** kolbek funksiyasi faqat sof chizish bilan shug'ullanadi: maysazor fon tasviri chiziladi, `moles` ro'yxatidagi ko'rsichqonlardan faqat `visible == True` (ko'rinadigan) bo'lganlari chiziladi, so'ngra bolg'acha va joriy ochko (`score`) ekranga chiqariladi.

🔢 36\~53-qatorlardagi **update** kolbek funksiyasi o'yin siklining yuragi bo'lib, soniyasiga taxminan 60 marta (60 FPS) chaqiriladi. Bu yerda ikkita asosiy ish bajariladi:

1. **Ko'rsichqonlarning tasodifiy paydo bo'lishi va yo'qolishi** (39\~41-qatorlar):\
   `random.randint(0, 10) == 0` sharti orqali juda tez ham, juda sekin ham bo'lmagan qulay oraliqda tasodifan bir ko'rsichqon tanlanadi (`random.choice(moles)`) va uning `visible` xususiyati teskarisiga (`not mole.visible`) o'zgartiriladi.
2. **Ko'rsichqonni urishni aniqlash** (43\~52-qatorlar):\
   Foydalanuvchi ko'rsichqonni urganini aniqlash uchun quyidagi **3 ta shart** bir vaqtda bajarilishi kerak:
   * Bolg'acha pastga zarba berayotgan holatda bo'lishi kerak (`hammer_pressed == True`)
   * Ko'rsichqon yer tagida yashiringan emas, ekranda ko'rinib turishi kerak (`mole.visible == True`)
   * Bolg'acha va ko'rsichqon o'rtasida piksel darajasidagi aniq to'qnashuv bo'lishi kerak (`mole.collide_pixel(hammer)`)

Ushbu 3 ta shart bajarilganda quvnoq zarba ovozi yangraydi (`sounds.toi.play()`), urilgan ko'rsichqon `moles` ro'yxatidan o'chiriladi va hisob 1 taga oshiriladi (`score += 1`). Bitta zarba bilan birdaniga bir nechta ko'rsichqon tushib ketmasligi uchun `break` orqali sikldan darhol chiqiladi. Agar barcha ko'rsichqonlar tutilsa (`len(moles) == 0`), 1.4 bo'limda o'rgangan soat yordamchisi **`clock.schedule(game.exit, 2)`** orqali 2 soniyadan so'ng o'yin chiroyli tarzda yakunlanadi.

🔢 55-56-qatorlardagi **on\_mouse\_move** kolbek funksiyasida `hammer.pos = pos` orqali sichqoncha ko'rsatkichi harakatiga mos ravishda bolg'acha ekranda real vaqtda ergashib yuradi.

🔢 58\~68-qatorlar sichqoncha bosilgandagi rezina bolg'acha zarbasi animatsiyasini boshqaradi:

1. 58\~62-qatorlardagi **`on_mouse_down`**:
   * Sichqoncha tugmasi bosilganda bolg'acha ko'rsichqonni urishi uchun 75 daraja burchakka tez (0.1 soniyada) buriladigan **`animate`** funksiyasi ishga tushadi.
   * Bu vaqtda **`hammer_pressed = True`** qilib yoqiladi, natijada bolg'acha pastga tushayotgan paytda `update()` funksiyasida zarba aniqlanishi mumkin bo'ladi.
   * Bolg'acha 75 darajaga to'liq yetib animatsiya tugagach, avtomatik ravishda 65-qatordagi `animation_done` kolbek funksiyasi chaqiriladi.

{% hint style="info" %}
`animate()` — obyekt xususiyatlarini vaqt o'tishi bilan mayin o'zgartirib beruvchi Pygame Zeroning ichki funksiyasidir.

* **Nishon obyekt (`hammer`)**: animatsiya qo'llanadigan obyekt
* **Maqsadli xususiyat (`angle=75`)**: o'zgartiriladigan xususiyat nomi va oxirgi qiymati
* **`tween='accelerate'`**: animatsiya effekti (`'linear'` bir tekis tezlik bo'lsa, `'accelerate'` borgan sari tezlashuvchi harakatdir)
* **`duration=0.1`**: animatsiya davom etish vaqti (0.1 soniya)
* **`on_finished=animation_done`**: animatsiya tugashi bilanoq avtomatik chaqiriladigan kolbek (Callback) funksiya

Pygame Zero jami 10 xil tween animatsiya effektlarini taqdim etadi, to'liq parametrlarni [rasmiy hujjatlar](https://pygame-zero.readthedocs.io/en/stable/builtins.html#animations)dan ko'rishingiz mumkin.
{% endhint %}

2. 65\~68-qatorlardagi **`animation_done`**:
   * Urib bo'lgan bolg'achani yana dastlabki burchak (40 daraja) holatiga ko'tarish animatsiyasini bajaradi.
   * Shu bilan birga **`hammer_pressed = False`** ga o'zgartirilib, bolg'acha yuqoriga ko'tarilayotganda ko'rsichqonlar tasodifan urilib ketmasligi uchun zarba holati xavfsiz o'chiriladi.

Shu bilan ko'rsichqon o'yinining barcha kodlari tushuntirildi. O'yin natijasini ko'rib chiqish bilan ushbu bo'limni yakunlaymiz.

<figure><img src="../.gitbook/assets/image (1) (1).gif" alt=""><figcaption></figcaption></figure>

Ushbu kitobni to'liq yakunlaganingiz bilan sizni yana bir bor chin dildan tabriklayman! Siz nihoyat Pygame Zero boshlang'ich bosqichini muvaffaqiyatli bosib o'tdingiz. Endi siz Pygame Zeroning yanada chuqurlashtirilgan keyingi bosqichiga o'tishga to'liq tayyorsiz. [Keyingi bosqich kitobi](https://roboticsware.gitbook.io/python-pygame_zero)da siz yanada haqiqiy va qiziqarli o'yinlarni yaratish orqali Python dasturlash mahoratingizni yangi cho'qqilarga olib chiqasiz. Matnli dasturlashdagi ilk qadamlaringizda sizga hamroh bo'lganimdan mamnunman. Dasturlash yo'lingizda muvaffaqiyatlar tilayman!

☀️ Muallif tomonidan 2024 yilning jazirama yozida taqdim etildi. ☀️
