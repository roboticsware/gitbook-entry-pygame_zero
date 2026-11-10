# 5.1.4 Kuchuk va mushuk Salom aytadi4 (Ketma-ketlik)

Bu safar mushuk obyektini yaratish va uni ekranda ko'rsatish navbati keldi. Kuchuk obyekti bilan allaqachon kod yozganimiz uchun bu juda qiyin bo'lmaydi. Biroq quyidagi 11-qatorda yangi xususiyat paydo bo'ldi, uning vazifasini **flip_x** nomidan ham anglash mumkin. Entry blokli kodlashda mushuk kuchuk bilan yuzma-yuz turishi uchun qo'shilgan ["shaklni chapga-o'ngga aylantirish" bloki]ni eslasangiz, bu xususiyat aynan o'sha vazifani bajaradi. Ya'ni x yo'nalishida (gorizontal) tasvirni akslantirish uchun `True` qiymatini berib, ekranda teskari burilgan holda chiziladi.

{% code lineNumbers="true" %}

```python
from pgzhelper import *

TITLE = 'Kuchuk va mushuk salom aytadi'
WIDTH = 480
HEIGHT = 270

dog = Actor('dog', (100, 150))
dog.scale = 0.5
cat = Actor('cat', (350, 150))
cat.scale = 0.5
cat.flip_x = True

def draw():
    screen.fill('white')
    dog.draw()
    cat.draw()
```

{% endcode %}

Endi navbat kuchuk va mushukning navbatma-navbat salomlashishi va xayrlashishiga keldi.

Boshlovchilar ko'pincha "kuchuk 2 soniya gapirsin, so'ng to'xtab mushuk 2 soniya gapirsa bo'lmaydimi?" deb o'ylab, Pythonning `time.sleep()` kabi to'xtatuvchi (blocking) funksiyasini ishlatishga harakat qilishadi. Ammo oldingi 1.3 bo'limda ta'kidlanganidek, o'yinda vaqtni to'xtatib qo'ysangiz (bloklash, Blocking), butun o'yin sikli muzlab qoladi, ekran yangilanmaydi va boshqa harakatlar ham to'xtab qoladi.

Shuning uchun o'yin dasturlashda ekranni to'xtatmasdan chizishda davom etgan holda (bloklamaydigan, Non-blocking), vaqt oqimini soatga (`clock`) topshirib suhbat tartibini boshqarish zarur.

### Bir martalik vaqt rejalashtiruvchi yordamchi: `clock.schedule`

Oldingi 1.3 bo'limda belgilangan vaqtda takroriy ravishda funksiyani chaqirib beradigan `clock.schedule_interval`ni o'rgandik. Bu safar uning sherigi bo'lgan **`clock.schedule`**dan foydalanamiz.

```python
clock.schedule(topshiriq_funksiya_nomi, kechikish_vaqti_soniyada)
```

`clock.schedule` takroriy chaqirmaydi, balki **ko'rsatilgan vaqt (soniya) o'tgandan so'ng kolbek funksiyani "faqat bir marta" ishga tushirib beradi**.

Shuning uchun kuchuk va mushukning har bir gapini alohida kichik funksiyalarga joylashtirib, vaqt farqi bilan `clock.schedule` orqali rejalashtirib qo'yilsa, murakkab sintaksissiz ketma-ket ishlaydigan intuitiv kod hosil bo'ladi.

To'liq tayyor kod quyidagicha:

{% code lineNumbers="true" %}

```python
from pgzhelper import *

TITLE = 'Kuchuk va mushuk salom aytadi'
WIDTH = 480
HEIGHT = 270

dog = Actor('dog', (100, 150))
dog.scale = 0.5
cat = Actor('cat', (350, 150))
cat.scale = 0.5
cat.flip_x = True

def draw():
    screen.fill('white')
    dog.draw()
    cat.draw()

def dog_talk1():
    dog.say('Vov-vov!', fontname='nanum_square')

def cat_talk1():
    cat.say('Miyov~', fontname='nanum_square')

def dog_talk2():
    dog.say('Xayr~', fontname='nanum_square')

def cat_talk2():
    cat.say('Yaxshi qol!', fontname='nanum_square')

clock.schedule(dog_talk1, 1)
clock.schedule(cat_talk1, 2)
clock.schedule(dog_talk2, 4)
clock.schedule(cat_talk2, 6)
```

{% endcode %}

Koddagi asosiy qismlarni birma-bir ko'rib chiqamiz:

- **20~31-qatorlar (`dog_talk1` ~ `cat_talk2`)**:
  - Har bir suhbat paytida bajarilishi kerak bo'lgan ishlarni o'z ichiga olgan kolbek funksiyalardir.
  - `pgzhelper` kutubxonasidagi **`say`** funksiyasidan foydalanib ekranda gapirish pufakchasi (dialog buluti) ko'rsatiladi. `say` funksiyasi ekranni to'xtatmaydigan no-bloklovchi (Non-blocking) funksiya bo'lgani sababli o'yin sikliga to'sqinlik qilmaydi.
- **33~36-qatorlar (`clock.schedule`)**:
  - Soat yordamchisiga ma'lum vaqt o'tgach tegishli suhbat funksiyalarini chaqirib berish topshiriladi.
  - O'yin boshlangandan so'ng **1 soniya o'tib** kuchukning birinchi salomi (`dog_talk1`), **2 soniya o'tib** mushukning javobi (`cat_talk1`), **4 soniya o'tib** kuchukning xayrlashuvi (`dog_talk2`), va **6 soniya o'tib** mushukning so'nggi xayrlashuvi (`cat_talk2`) navbati bilan ishga tushadi.
  - 1.3 bo'limda o'rgangan muhim qoidaga binoan, soatga topshiriq berayotganda funksiya nomiga **qavslar `()` qo'yilmasdan faqat funksiya nomi uzatilganini** yana bir bor ko'rishingiz mumkin.

{% hint style="info" %}
**Haqiqiy o'yinlardagidek yanada mukammalroq kodlash usuli qiziqmi?**  
Ushbu misol kitobning eng birinchi misoli bo'lgani uchun, shart operatorlari (`if/elif`) yoki o'zgaruvchi qamrovi (`global`) kabi mavzularni hali o'rganmagan o'quvchilarni hisobga olib, eng sodda va tushunarli bo'lgan `clock.schedule` ketma-ket rejalashtirish usulida yozildi.

Agar dialoglar soni o'nlab bo'lib ko'payganda, professional o'yinlarda ishlatiladigan holat o'zgaruvchisi (`step`) va `clock.schedule_interval` birlashgan yanada mukammal usul **[Ilova: Kuchuk va mushuk suhbatini yanada mukammal kodlash](../ilova/ilgori_kuchuk_mushuk.md)** bo'limida batafsil yoritilgan, qiziqqanlar ushbu ilovaga murojaat qilishlari mumkin!
{% endhint %}

---

### Shrift (Font) sozlamalari

Kodda `say` funksiyasidan foydalanayotganda `fontname='nanum_square'` argumenti berilganini ko'rishingiz mumkin.  
Mu editorining standart shriftida ba'zi maxsus belgilar yoki tillar shrifti mavjud bo'lmasa, matn ko'rinmasligi yoki belgilar kvadrat shaklida buzilib ko'rinishi mumkin. Buni hal qilish uchun ekranga chiqarishda maxsus shrift ko'rsatiladi.

5.1.1 bo'limda ta'kidlaganimizdek, shriftlar ham o'yinda ishlatiladigan resurslar (rasm, yozuv, ovoz va hk) qatoriga kiradi va ular doimo maxsus belgilangan papkada (`fonts`) joylashishi shart. Shrift papkasini Mu editori yuqori qismidagi **Fonts (Shriftlar)** tugmasini bosib ochish mumkin va kerakli shrift fayli o'sha yerda bo'lishi lozim.

<figure><img src="../.gitbook/assets/capture1.png" alt=""><figcaption></figcaption></figure>

{% hint style="info" %}
**Shrift fayli formati bo'yicha eslatma**  
Odatda shrift formatlari TTF va OTF turlariga bo'linadi, lekin Pygame Zero faqat **`.ttf` (TrueType Font)** kengaytmali shrift fayllarini qo'llab-quvvatlaydi. Shuning uchun `.otf` shriftlarini qo'yib matn chiqmayotganiga hayron bo'lmang.
{% endhint %}

Shu bilan Entry boshlang'ich kitobidagi birinchi misol bo'lgan "Kuchuk va mushuk salom aytadi" loyihasini Pygame Zero orqali to'liq kodlab chiqdik. Natija quyidagicha ko'rinishda bo'ladi:

<figure><img src="../.gitbook/assets/Kapture 2024-07-17 at 17.57.45.gif" alt=""><figcaption></figcaption></figure>

Xulosa qilib aytganda, Entry blokli kodlashda har bir obyekt mustaqil kodga ega bo'lib parallel ishlayotgandek ko'ringan bo'lsa, matnli dasturlash muhiti bo'lgan Pygame Zeroda ulkan **o'yin sikli (Game Loop)** ichida barcha obyektlarning holati va vaqti markazlashgan holda boshqariladi.

Ushbu misol orqali sahnani yaratish, qahramon (Actor) obyektlarini hosil qilish, soat (`clock`) va kolbek funksiyalari yordamida vaqtga mos ketma-ketlikda o'zaro harakatlanish kabi zamonaviy o'yin dasturlashning asosiy tuzilishi bilan muvaffaqiyatli tanishdik.

Birinchi misolni muvaffaqiyatli yakunlaganingiz bilan tabriklaymiz, navbatdagi ikkinchi misolga o'tamiz!
