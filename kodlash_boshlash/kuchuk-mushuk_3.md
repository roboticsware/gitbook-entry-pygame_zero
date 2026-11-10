# 5.1.3 Kuchuk va mushuk Salom aytadi3 (Ketma-ketlik)

Oldingi 5.1.1 bo'limda biz o'yin sahnasini (orqa fon) tayyorlab, `draw` funksiyasi bilan tanishdik, 5.1.2 bo'limda esa sahnadagi bosh qahramon bo'lgan Kuchuk (Actor) obyektini yaratib ekranga chiqardik.

Endi biz amalga oshirishimiz kerak bo'lgan harakat — kuchuk har 1 soniyada vovullashi yoki mushuk bilan navbatma-navbat salomlashishi uchun vaqtni boshqarishdir. Pygame Zero buning uchun vaqt bilan ishlashga mo'ljallangan ichki vosita — **`clock.schedule_interval`** funksiyasini taqdim etadi.

Biroq bu funksiyani to'g'ri tushunish va ishlatish uchun avval sodda darajada tanish bo'lgan **"kolbek funksiyasi"** (Callback function) nima ekanligini juda aniq bilib olishimiz zarur. Chunki kolbek funksiyasining ishlash tamoyilini bilmay turib kod yozganda ko'pchilik duch keladigan xatoliklar mavjud. Ushbu bo'limda sodda misollar va hayotiy o'xshatishlar orqali kolbek funksiyasini to'liq o'rganib chiqamiz.

### Men chaqiradigan funksiya vs Boshqalar men uchun chaqirib beradigan funksiya

Python asosiy sintaksisida o'rgangan oddiy funksiyalarimiz qanday ko'rinishda edi? Biz funksiyani o'zimiz e'lon qilmiz (`def`) va kerak bo'lganda nomini aytib o'zimiz chaqiramiz (ishga tushiramiz).

```python
def dog_bark():
    print("Vov-vov!")

dog_bark()
```

Kodda `dog_bark()` deb yozgan paytda, kompyuter darhol funksiya ichiga kirib `"Vov-vov!"` matnini chiqaradi. **O'zim xohlagan paytda o'zim to'g'ridan-to'g'ri chaqirishim** — bu funksiyani chaqirishning eng odatiy usulidir.

Biroq **kolbek funksiyasi (Callback Function)** butunlay boshqacha ishlaydi. Tushunish oson bo'lishi uchun oldingi tushuntirishni eslaylik: ingliz tilidagi Callback so'zining ma'nosi **"keyinroq qayta (Back) chaqir (Call)"** deganidir. Ya'ni men hoziroq uni ishga tushirmayman, balki **tashqi biror tizimga (tizim, o'yin sikli, taymer va hk) "ma'lum shart bajarilganda yoki belgilangan vaqt kelganda, o'shanda mening funksiyamni o'rnimga ishga tushirib ber" deb oldindan topshirib qo'yadigan funksiya**ni anglatadi.

| Oddiy funksiya      | Men hoziroq to'g'ridan-to'g'ri chaqirib ishga tushiraman (`dog_bark()`)                                       |
| ------------------- | ------------------------------------------------------------------------------------------------------------- |
| **Kolbek funksiya** | **Tashqi tizimga (soat, hodisa va hk) topshirib qo'yiladigan va keyinroq o'rnimizga chaqiriladigan funksiya** |

Eslab ko'rsak, biz kolbek funksiyasidan allaqachon foydalanganmiz:

* **Entry-Pythondagi `when_start()`**: Kod ichida `when_start()` funksiyasini o'zimiz to'g'ridan-to'g'ri chaqirmagan bo'lsak ham, foydalanuvchi **\[Boshlash] tugmasini bosgan paytda** Entry tizimi bizning o'rnimizga uni o'zi avtomatik chaqirgan.
* **Pygame Zerodagi `draw()`**: Biz `draw()` funksiyasini to'g'ridan-to'g'ri chaqirmasak ham, Pygame Zero **ekranni har safar yangidan chizganda (1 soniyada taxminan 60 marta)** uni o'zi avtomatik chaqirib turadi.

#### Boshlovchilar eng ko'p adashadigan asosiy nuqta: qavslar`()` siri

Bu yerda Python boshlovchilari eng ko'p adashadigan muhim nuqta paydo bo'ladi. Bu funksiya nomi orqasidagi **qavslarning `()` bor yoki yo'qligi**dir.

* **`dog_bark()`** (qavslar bor): Shu funksiya ichidagi barcha kodlarni hoziroq ishga tushir degan ma'noni bildiradi.
* **`dog_bark`** (qavslar yo'q): Funksiyaning o'ziga ishora qiladi.

Bu farqni taom pishirishga o'xshatib ko'raylik:

> * **`taom_pishirish()`** : Hoziroq qozonga suv quyib, gazni yoqib tayyor taom pishirish harakati.
> * **`taom_pishirish`** : Taom pishirmasdan, **"taom pishirish retsepti yozilgan qog'oz"**&#x6E;ing o'zi.

Agar do'stingizga: "1 soatdan keyin qornim ochadi, o'shanda shu usulda taom pishirib ber", deb iltimos qilmoqchi bo'lsangiz, unga nima berasiz? Hozir pishirib qo'yilsa, 1 soatdan keyin sovib qoladigan taomni (`taom_pishirish()`) bermaysiz, balki **retsept qog'ozi (`taom_pishirish`)**&#x6E;i berasiz, toki do'stingiz 1 soatdan keyin o'sha qog'ozga qarab taom pishirishni boshlay olsin.

Python kodida bu farqni ko'rib chiqaylik:

```python
def dog_bark():
    print("Vov-vov!")

print(dog_bark())

print(dog_bark)
```

Natija:

```
Vov-vov!
None
<function dog_bark at 0x...>
```

Qavslar qo'yilganda (`dog_bark()`) funksiya darhol ishga tushadi. Ammo qavslar qo'yilmasa (`dog_bark`), funksiya bajarilmaydi, balki uning o'zi kompyuter xotirasida qayerda saqlanayotganligi ko'rsatiladi.

#### Funksiyani boshqa biror kishiga topshirish (Argument sifatida uzatish)

Pythonda funksiyalar ham xuddi sonlar yoki matnlar kabi boshqa funksiyalarga argument sifatida uzatilishi mumkin.

```python
def dog_bark():
    print("Vov-vov! Salom!")

def helper(action):
    print("Yordamchi ishni boshlaydi.")
    action()
    print("Yordamchi ishni yakunladi.")

helper(dog_bark)
```

**\[Natija]**

```
Yordamchi ishni boshlaydi.
Vov-vov! Salom!
Yordamchi ishni yakunladi.
```

`helper` funksiyasini chaqirganda `dog_bark()` emas, balki **`dog_bark`** deb uzatilganiga e'tibor bering. `helper` funksiyasi qabul qilib olgan `dog_bark` retseptini o'z ichida `action()` shaklida **o'rnimizga chaqirib berdi (Callback)**.

{% hint style="warning" %}
**Agar qavslar qo'yib `helper(dog_bark())` deb yozilsa nima bo'ladi?**\
Yordamchiga retsept qog'ozini topshirishdan oldin o'zimiz darhol vovullab qo'yamiz va yordamchiga esa bo'sh qiymat (`None`) o'tib ketib, xatolik yuzaga keladi!
{% endhint %}

### Pygame Zeroning soatiga (`clock`) topshiriq rejalashtirish

Endi biz kolbek funksiyasini o'rganganning asl sababi — **`clock.schedule_interval`**&#x6E;i ko'rib chiqamiz.

O'yinlarda vaqt juda muhim. Masalan, "har 1 soniyada kuchukcha vovullasin" degan qoidani qanday amalga oshirish mumkin?\
Boshlovchilar ko'pincha Pythonning `time.sleep(1)` kabi kodini eslashadi. Ammo o'yinda `sleep` ishlatilsa, 1 soniya davomida butun o'yin sikli muzlab qoladi, ekran ham to'xtaydi va sichqoncha/klaviatura kiritishlari ham ishlamay qoladi.

Shuning uchun Pygame Zero o'yin sikliga xalaqit bermasdan vaqtni o'lchaydigan aqlli vaqt boshqaruvchisi — **`clock` (soat obyekti)**&#x6E;i taqdim etadi. Biz bu soatga quyidagicha iltimos qilishimiz kifoya:

> **"Soat! Mana senga topshiriq qog'ozi (`dog_bark`), har 1 soniyada shu funksiyani mening o'rnimga chaqirib ber (Callback)!"**

Buni kodda ifodalaydigan funksiya aynan **`clock.schedule_interval`** hisoblanadi.

```python
clock.schedule_interval(topshiriq_funksiya_nomi, takrorlanish_vaqti_soniyada)
```

Mu editorida darhol ishga tushirish mumkin bo'lgan sodda amaliy kod yozib ko'raylik:

{% code lineNumbers="true" %}
```python
from pgzhelper import *

TITLE = 'Har 1 soniyada vov-vov!'
WIDTH = 480
HEIGHT = 270

def dog_bark():
    print("Vov-vov! 1 soniya o'tdi!")

clock.schedule_interval(dog_bark, 1.0)

def draw():
    screen.fill('white')
```
{% endcode %}

Ushbu kodni saqlab, Mu editorining **Play (Ishga tushirish)** tugmasini bosing.\
Ekranda faqat oq oyna ko'rinsa-da, Mu editorining pastki qismidagi konsol (terminal) oynasida har **1 soniyada aniq `Vov-vov! 1 soniya o'tdi!`** jumlasi muntazam chiqib turganini ko'rishingiz mumkin.

```
Vov-vov! 1 soniya o'tdi!
Vov-vov! 1 soniya o'tdi!
Vov-vov! 1 soniya o'tdi!
...
```

Kodning hech qayerida `dog_bark()` funksiyasini to'g'ridan-to'g'ri ishga tushirmagan bo'lsak-da, Pygame Zerodagi `clock` yordamchisi har 1 soniyani sanaganda bizning o'rnimizga `dog_bark` funksiyasini chaqirib bermoqda (**Call Back**).

{% hint style="info" %}
**Muntazam takrorlanadigan topshiriqni to'xtatish kerak bo'lsa-chi?**\
Soatga topshirilgan vazifani bekor qilish uchun **`clock.unschedule(dog_bark)`** funksiyasini chaqirish mumkin. Bu yerda ham bekor qilinadigan funksiya nomini (`dog_bark`) qavslarsiz berish kerak bo'ladi.
{% endhint %}

### Xulosa

Ushbu bo'limda o'rganilgan asosiy jihatlarni umumlashtiramiz:

1. **Kolbek funksiya nima?**: O'zimiz to'g'ridan-to'g'ri chaqirmaydigan, balki tizim yoki yordamchi (`clock`, sichqoncha hodisalari va hk) ma'lum shart yoki muddatda **keyinroq bizning o'rnimizga chaqirishi uchun topshirib qo'yiladigan funksiya**.
2. **Qavslar `()` siri**: `funksiya()` — bu **"hoziroq ishga tushirish"**, qavssiz `funksiya` esa — **"funksiya nomi (topshiriq qog'ozi)"**&#x6E;ing o'zi.
3. **`clock.schedule_interval`dan foydalanish qoidasi**: Soat yordamchisiga vazifa yuklaganda albatta **qavslarsiz, faqat funksiya nomini (`dog_bark`)** uzatish kerak.

Endi biz Pygame Zeroda vaqt va hodisalarni boshqarishning muhim asosiy tushunchasini puxta egalladik.\
Keyingi bo'limda sahnaga mushuk obyektini qo'shib, ikkala obyekt vaqtga mos ravishda navbat bilan bir-biri bilan salomlashishi kodini yakunlaymiz.
