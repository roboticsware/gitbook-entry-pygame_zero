# Kuchuk va mushuk suhbatini yanada mukammal kodlash (clock.schedule_interval)

Asosiy matn 5.1.4 bo'limida birinchi misol ekanligi hisobga olinib, hali shart operatorlari (`if/elif`) va global o'zgaruvchilarni (`global`) o'rganmagan o'quvchilar darajasiga mos ravishda `clock.schedule` yordamida 4 ta suhbat funksiyasini ketma-ket rejalashtirish usuli qo'llangan edi.

Ammo qahramonlarning suhbati 10 ta, 100 ta gapga ko'payib ketsa nima bo'ladi? Har bir gap uchun yangi funksiya yaratish va `clock.schedule`ni o'nlab marta chaqirish juda noqulay va samarasiz bo'ladi.

Haqiqiy o'yin dasturlashda bunday ko'p bosqichli suhbatlar yoki holat o'zgarishlarini boshqarishda **"suhbat bosqichini bildiruvchi holat o'zgaruvchisi (State Variable)"** va **`clock.schedule_interval`** birlashtirilib, yagona taymer yordamida ixcham va toza boshqariladi. Ushbu ilovada aynan shu ilg'or kodlash usulini ko'rib chiqamiz.

---

### Suhbatni boshqarish bo'yicha to'liq kod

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

step = 1

def next_talk():
    global step
    step += 1
    if step > 4:
        clock.unschedule(next_talk)

clock.schedule_interval(next_talk, 2.0)

def draw():
    screen.fill('white')
    dog.draw()
    cat.draw()

    if step == 1:
        dog.say('Vov-vov!', fontname='nanum_square')
    elif step == 2:
        cat.say('Miyov~', fontname='nanum_square')
    elif step == 3:
        dog.say('Xayr~', fontname='nanum_square')
    elif step == 4:
        cat.say('Yaxshi qol!', fontname='nanum_square')
```

{% endcode %}

---

### Kodning chuqur tahlili

Ushbu kod asosiy matndagi koddan nimasi bilan farq qilishini 3 ta asosiy tushuncha orqali ko'rib chiqamiz.

#### 1. Holat o'zgaruvchisi (`step = 1`)

13-qatordagi `step = 1` o'yinda ayni paytda nechanchi gap aytilayotganini eslab qoluvchi **holat o'zgaruvchisi (State Variable)** hisoblanadi. Dastur boshlanganda 1-bosqichdan (kuchukning birinchi gapi) start oladi.

#### 2. `global` kalit so'zi va `clock.schedule_interval`

15~19-qatorlardagi `next_talk` funksiyasi 21-qator tufayli **har 2.0 soniyada soat tomonidan muntazam chaqirib turiladi**.

```python
def next_talk():
    global step
    step += 1
    if step > 4:
        clock.unschedule(next_talk)
```

- **`global step`**: Python qoidasiga ko'ra, funksiya tashqarisida e'lon qilingan o'zgaruvchining qiymatini funksiya ichida yangilash (`step += 1`) uchun "men o'zgartirmoqchi bo'lgan o'zgaruvchi tashqaridagi global o'zgaruvchidir" deb oldindan bildirish kerak. Buning uchun Pythonning maxsus `global` kalit so'zi ishlatiladi. (Bu mavzu [5.5 o'zgaruvchilar bo'limlari](../kodlash_boshlash/sakrashni_sanash.md)da batafsil yoritilgan.)
- **`clock.unschedule(next_talk)`**: Suhbat jami 4 ta bosqichdan iborat bo'lgani sababli, `step` 4 dan oshganda (`step > 4`) soatning qayta ishlashiga ehtiyoj qolmaydi. Bu vaqtda `clock.unschedule` chaqirilsa, soat yordamchisiga topshirilgan takroriy vazifa bekor qilinadi.

#### 3. `draw()` ichidagi shartli tarmoqlanish (`if/elif`)

23~35-qatorlardagi `draw` funksiyasi har bir kadrda ekranni tozalab, qahramonlarni chizgandan so'ng, `step` ning joriy qiymatiga qarab qaysi matn ko'rsatilishini hal qiladi:

- `step == 1` bo'lsa: kuchuk 'Vov-vov!' deydi
- `step == 2` bo'lsa: mushuk 'Miyov~' deydi
- `step == 3` bo'lsa: kuchuk 'Xayr~' deydi
- `step == 4` bo'lsa: mushuk 'Yaxshi qol!' deydi

Ushbu usul ekranni umuman to'xtatmaydigan to'liq no-bloklovchi (Non-blocking) usul bo'lib, suhbat mazmuni qanchalik ko'p bo'lsa ham faqat bitta soat taymeridan (`clock.schedule_interval`) foydalanilgani sababli yirik o'yin loyihalarida keng qo'llaniladigan standart andozadir.
