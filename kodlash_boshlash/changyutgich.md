# 5.3 Robot changyutkich to'siqga duch kelsa nima bo'ladi? (Shart)

Bu uchinchi, "Robot changyutgich" misoli. Bu misolda biz ilgari foydalanmagan Actor obyektlarining qo'shimcha harakatlari(metodlari) keltirilgan, ammo oldingi boblarda o'rganilgan asosiy tamoyillar unchalik o'zgarmaganligi sababli, bu juda qiyin bo'lmasligi kerak.

{% code lineNumbers="true" %}
```python
from pgzhelper import *

WIDTH = 960
HEIGHT = 540

robot = Actor('cleaner', (WIDTH / 2, HEIGHT / 2))
robot.scale = 0.3
robot.angle = 90
robot.brush_init((WIDTH, HEIGHT), 50, 'white')
robot.brush_start()

def draw():
    screen.blit('floor', (0, 0))
    robot.brush_draw()
    robot.draw()

def update():
    robot.move_forward(10)

    if robot.top < 0 or robot.right > WIDTH \
        or robot.bottom > HEIGHT or robot.left < 0:
        robot.move_back(10)
        robot.angle += 133
```
{% endcode %}

🔢 Birinchidan, 3-4 qatorlarda ekran o'lchami mavjud o'lchamdan ikki barobarga oshirildi (480 kenglik, 270 balandlik). Buning alohida sababi yo'q, bu faqat ijro natijasi ekranini kattaroq hajmda ko'rish uchundir.

🔢 6-qatorda robot changyutgichni ekranning o'rtasiga joylashtirish uchun markaziy koordinata gorizontal va vertikal uzunliklarning yarmiga o'rnatildi.

🔢 8-qatorda robot changyutgich obyekti birinchi marta ishga tushirilganda ekranda yuqoriga qarab harakatlanishi uchun uning boshlang'ich burchagi 90 darajaga o'rnatiladi.

🔢 9~10-qatorlar robot changyutgichning harakat izlarini bo'yash uchun mo'ljallangan cho'tka kodidir. 9-qatordagi **brush_init** funksiyasi (metodi) orqali cho'tka bo'yaladigan umumiy maydon, qalinlik va rangning 3 ta argumenti berilib asosiy sozlashlar amalga oshirilgach, 10-qatordagi **brush_start** funksiyasini (metodini) chaqirib changyutgich cho'tkasini ishga tushiramiz va iz chizishga tayyorlanamiz.

🔢 13-qatorda nihoyat birinchi marta o'yinimizga o'yin foni kiritildi. O'yin fonini (yog'och pol tasviri) chizish kodi bo'lib, o'yin ekranini bildiruvchi **screen** ichki obyektidan foydalaniladi. screen obyekti ichida bir nechta funksiyalar (metodlar) mavjud bo'lib ([batafsil ma'lumot](https://pygame-zero.readthedocs.io/en/stable/builtins.html#screen) uchun Pygame Zero qo'llanmasiga qarang), ulardan biri bo'lgan **blit** funksiyasi (metodi) orqali (0, 0) koordinatadan boshlab pol tasviri ekranga chiqariladi.

🔢 14-15-qatorlarning ketma-ketlik tartibi muhimdir, chunki qaysi biri birinchi chizilishiga qarab yo'l changyutgich ustidan ko'rinib qolishi mumkin. Shuning uchun avval harakat yo'lini bo'yab, uning ustiga changyutgichni chizish tabiiy ko'rinadi.

🔢 17-qatorda paydo bo'lgan **update** **kolbek funksiyasi** ulkan o'yin sikli strukturasini tashkil etuvchi asosiy funksiya bo'lib, **o'yinda doimiy ravishda o'zgarib turadigan narsalar** (bu yerda Actor obyektini harakatlantirish) yoki **doimiy tekshirilishi kerak bo'lgan narsalar** (bu yerda harakatlanish joyi) uchun kod yoziladigan qismdir. Shuning uchun robot changyutgich har safar 10 o'lchamda takroriy harakatlanishi uchun 18-qatorda **move_forward(10)** ishlatilgan.

🔢 Nihoyat, 20-qatordan keyingi kod shart operatori bo'lib, robot changyutgich o'yin ekrani chetiga yetgandagi harakatini ifodalaydi. Bu qism odatiy Entry kodlashidan biroz farq qiladi. _Entryda o'yin ekranining chegarasi devor (wall) deb nomlanib, devor obyekt kabi qaralar va chegarada boshqa obyekt unga tegdimi (to'qnashdimi) deb obyektlararo to'qnashuvni tekshirish usuli ishlatilar edi._ Biroq **Pygame Zeroda o'yin ekrani chegarasining o'zi hech qanday obyekt emas.** Shu sababli **ekran chegarasiga yetganlikni tekshirish doimiy harakatdagi robot changyutgichning joriy koordinatalari orqali aniqlanadi**.

Masalan, robot.top qiymati 0 dan kichik bo'lishi robot changyutgich ekranning yuqori chegarasidan chiqib keta boshlagan vaqtni, robot.right qiymati esa butun ekranning kengligidan katta bo'lishi ekranning eng o'ng tomonidan chiqa boshlagan paytni anglatadi. Bu paytda robot changyutgichni biroz (10 o'lchamga) orqaga tisariltirib, so'ngra yo'nalishini o'zgartirayotganiga e'tibor bering. Bunday algoritm kerakligining sababi: agar ekran chetiga yetganda darhol yo'nalish o'zgartirilsa, ba'zan burilgan zahoti ham u hali ham ekran chetida deb hisoblanib, ketma-ket burilishlar sodir bo'ladi va oqibatda boshqa yo'nalishga chiqa olmay bir joyda qotib aylanaverishi mumkin. Buning oldini olish uchun atayin biroz orqaga harakatlantirilib, so'ng burilish amalga oshiriladi.

Ma'lumot uchun, 20-qator oxiridagi '\\' belgisi haqida qiziqayotganlar bo'lishi mumkin. 20-21-qatorlarga bo'lingan kod aslida 20-qatorning o'zida bitta uzun qatorda yozilishi kerak edi. Ammo muallif kodni o'qishda tez va tushunarli bo'lishi, ya'ni kod o'qilishini yaxshilash maqsadida uni atayin ikki qatorga ajratgan. **Kodlashda dastlab bitta qatordan iborat bo'lgan uzun kodni bir necha qatorga bo'lib yozmoqchi bo'lsangiz, bo'linayotgan qator oxiriga '\\' belgisini qo'yish orqali bu qator tugamaganini va keyingi qator bilan ulanishini albatta ko'rsatish kerak.**

Nihoyat, biz robot changyutgichning yakuniy natijalarini ko'rib chiqish orqali ushbu bobni yakunlaymiz.

<figure><img src="../.gitbook/assets/Screen Recording 2024-07-17 at 16.59.34 (2).gif" alt=""><figcaption></figcaption></figure>
