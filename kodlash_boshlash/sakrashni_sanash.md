# 5.5 Qo'llarni cho'zgan holda sakrashlar sonini sanang (O'zgaruvchi)

Entry blokli dasturlashda biz ko'pincha obyektlar animatsiyasidan foydalanganmiz. Pygame Zeroda ham xuddi shunday qilish mumkinmi? Albatta mumkin. Ushbu misolda biz birinchi marta Actor obyektlari animatsiyasidan foydalanamiz.

{% code lineNumbers="true" %}
```python
from pgzhelper import *

WIDTH = 480
HEIGHT = 270

boy = Actor('boy_1', (WIDTH / 2, HEIGHT / 2))
boy.scale = 0.5
boy.images = ['boy_1', 'boy_2', 'boy_3']
boy.fps = 4

times = 0
pressed = False

def draw():
    screen.fill('white')
    boy.draw()
    screen.draw.text('Times: ' + str(times), (20, 20), color='black')

def update():
    global times, pressed
    if pressed:
        if boy.animate() == 0:
            times += 1
            pressed = False

def on_mouse_down():
    global pressed
    pressed = True
```
{% endcode %}

🔢 8-qatorda **images** deb nomlangan obyekt xususiyati paydo bo'ldi. Nomidan ko'rinib turibdiki, u bir nechta rasmlarni ro'yxat (list) formatida saqlaydi va uning maqsadi obyekt tasvirlarini jonlantirishdir. Ro'yxatdagi 3 ta rasm ('boy_1', 'boy_2', 'boy_3') biz Entryda ko'rgan "qo'llarini ochib sakrayotgan bola" obyektining 3 ta shakli bilan bir xil.

<figure><img src="../.gitbook/assets/Screenshot 2024-10-09 at 14.13.30.png" alt="" width="269"><figcaption></figcaption></figure>

🔢 9-qatordagi **fps** animatsiyaning ijro tezligini belgilovchi xususiyatdir. **FPS** — **Frames Per Second (soniyadagi kadrlar soni)** so'zining qisqartmasidir.

Bolalikda darslik chetiga biroz farqli harakatdagi rasmlarni chizib, barmoq bilan tez varaqlaganda harakatlanayotgan multfilmdek ko'rinadigan flipbuk (Flip book)ni eslang. Kompyuter grafikasida o'sha qog'ozning har bir varag'i '**kadr (Frame)**' deb ataladi. Shunday qilib, FPS — "**1 soniyada nechta kadr (rasm) ko'rsatiladi?**" degan tezlik o'lchovidir.

Kompyuter o'yinlarida ekran odatda soniyasiga 60 marta (60 FPS) juda tez yangilanadi. Ammo agar bolaning 3 ta sakrash rasmini 1 soniyada 60 kadr tezligida o'tkazsak, ko'z ochib yumguncha harakat tugab, harakatni umuman ajratib bo'lmay qoladi. Shuning uchun `boy.fps = 4` orqali **"ushbu qahramon 1 soniyada aniq 4 ta rasmni (ya'ni har bir rasm taxminan 0.25 soniyadan) ko'rsatsin"** deb animatsiya tezligini moslab beramiz.

🔢 22-qatorda paydo bo'lgan **animate** metodi Entrydagi "Keyingi shaklga o'zgartirish" bloki vazifasini bajaruvchi asosiy funksiyadir. `update()` funksiyasi 1 soniyada 60 marta chaqirilsa-da, `boy.animate()` biz belgilagan `fps` tezligiga mos vaqt oralig'idagina keyingi rasmga o'tkazadi.

`animate()` metodi yangi rasmga o'tgach, uning joylashuv indeksini (0, 1, 2) qaytaradi. Shuning uchun 22-qatordagi **`if boy.animate() == 0:`** sharti barcha rasmlar bir to'liq aylanib, yana birinchi rasmga (indeks 0) qaytganda, ya'ni sakrashning barcha harakatlari to'liq tugagan onda aniq ishlaydi. Aynan shu paytda 11-qatordagi global **times** o'zgaruvchisiga sakrashlar soni 1 taga qo'shiladi (`times += 1`) va 24-qatorda `pressed = False` qilinib, keyingi sichqoncha bosilishini kutish holatiga o'tadi.

🔢 12-qatordagi **pressed** o'zgaruvchisi sichqoncha tugmasi bosilgandagina (`on_mouse_down` orqali `pressed = True` bo'lganda) animatsiyani davom ettirish uchun holat o'zgaruvchisidir. Harakat tugagach, uni yana `False` holatiga qaytarish zarur, shundagina keyingi sichqoncha bosilishida animatsiya yana qaytadan ishlay oladi.

🔢 17-qatordagi **screen.draw.text** metodi ekranga matn chiqarish funksiyasidir. Birinchi argument matn mazmunini, ikkinchi argument koordinatani, va uchinchi argument matn rangini bildiradi. `'Times: ' + str(times)` ifodasi son turidagi `times` qiymatini **`str()`** ichki funksiyasi yordamida matnga aylantirib, oldingi so'zga birlashtirib (+) ekranga chiqaradi.

Shu tarzda butun ekranni to'xtatib qo'yuvchi bloklash kodi (`time.sleep`)siz, `pgzhelper`ning **`fps`** va **`animate()`** vositalaridan foydalanib o'yin sikli 60 FPS da ravon ishlashini saqlagan holda toza no-bloklovchi animatsiyani amalga oshirish mumkin!

Misolning natijasini ko'rib chiqish bilan ushbu bobni yakunlaymiz.

<figure><img src="../.gitbook/assets/image.gif" alt=""><figcaption></figcaption></figure>
