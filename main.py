import asyncio

from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message

from buttons import btn, kurslar,mentorlar

TOKEN = "8312658503:AAHTNGKKszRFPtxK4OY_4bInucJBdbNR0-4"
ADMIN_ID = 7485738561
bot = Bot(token=TOKEN)
dp = Dispatcher()

# Command handler
@dp.message(Command("start"))
async def command_start_handler(msg: Message) -> None:
    await msg.answer(f"Assalomu aleykum {msg.from_user.full_name}",reply_markup=btn)


@dp.message(F.text=="IT Live haqida")
async def btn1_reply(msg:Message):
    await msg.answer("""Biz haqimizda
IT LIVE ACADEMY - 08.09.2022 yil tashkil etilgan va hozirgacha faoliyat olib kelmoqda.
IT LIVE ACADEMY kompaniyasining asosiy faoliyat turi ikkiga bo'linadi, ~Kelayak kasblarga o'qitish -IT sohasida
xizmatlarini yetkazib berish dan iborat.
Bizning akademiyamiz axborot texnologiyalarining barcha tendensiyalari bilan yanidan tanishtiradi.
Shinam o'quv binosi va zamonaviy texnologiyalarga asoslangan kurslar dasturi bilan yurtimizning eng yirik, xalqaro
kompaniylarida IT karyerangizni boshlaysiz.""")


@dp.message(F.text=="📚Kurslar")
async def courses_reply(msg:Message):
    await msg.answer("Bizning kurslar",reply_markup=kurslar)


@dp.message(F.text=="🔙Orqaga")
async def back(msg:Message):
    await msg.answer("Asosiy menyu",reply_markup=btn)


@dp.message(F.text=="Foundation📖")
async def btn1_reply(msg:Message):
    await msg.answer("""Ba’zida “Foundation” – ITning boshlang‘ich bazaviy bilimlari degan ma’noda ishlatiladi.

Bunga quyidagilar kiradi:

Kompyuter asoslari

Tarmoq asoslari (networking basics)

Operatsion tizimlar

Dasturlashning boshlang‘ich tushunchalari

Cybersecurity asoslari

Ma’lumotlar bazasi (SQL basics)""")

@dp.message(F.text=="Fronted📕")
async def btn1_reply(msg:Message):
    await msg.answer("""🧱 Frontendning Foundation (asosiy) bo‘limlari
1️⃣ HTML – saytning skeleti

Web-sahifa tuzilishi

Taglar: <div>, <p>, <img>, <a>

Formlar, jadval, matnlar

Semantic HTML (header, footer)""")

@dp.message(F.text=="Backend🔖")
async def btn1_reply(msg:Message):
    await msg.answer("""1️⃣ Backend dasturlash tili

Quyidagilardan birini tanlab o‘rganiladi:

Python (Django, Flask, FastAPI)

JavaScript (Node.js)

Java (Spring)

PHP (Laravel)

C# (ASP.NET)

Go

👉 Asosiysi: bitta tilni chuqur bilish.""")

@dp.message(F.text=="Robototexnika🤖")
async def btn1_reply(msg:Message):
    await msg.answer("""🔧 Robototexnika nimalardan iborat? (4 asosiy yo‘nalish)
1️⃣ Mexanika

Robotning tanasi, oyoqlari, g‘ildiragi, qo‘li, dvigateli qanday tuzilishi.

Motorlar (DC, Servo, Stepper)

G‘ildiraklar

Qo‘llar va tutqichlar

Shassi (korpus)

👉 Bu robotning skeleti va mushaklari.""")

@dp.message(F.text=="Kiberxavfsizlik🔐")
async def btn1_reply(msg:Message):
    await msg.answer("""🔰 1. Google Cybersecurity Professional Certificate

Daraja: Beginner → Junior Security Analyst
Platforma: Coursera
Muddat: 6 oy (o‘zingizga qarab tezroq ham bo‘ladi)
Nimani o‘rgatasiz:

Fundamental cybersecurity

Linux va bash

SIEM (Splunk)

Incident response

Network security""")

@dp.message(F.text=="AI✈️")
async def btn1_reply(msg:Message):
    await msg.answer("""Najot Ta’lim — Sun’iy intellekt asoslari

2 oy davom etadi. 
kurslar.najottalim.uz

Kursda: Machine Learning, Deep Learning, neyron tarmoqlar, generativ AI (ChatGPT, DALL·E va boshqalar), prompt injiniring, no-code avtomatlashtirish. 
kurslar.najottalim.uz

O‘z kasbingizda AI’ni qanday ishlatishni o‘rgatadi.

MohirDev — Data Science va Sun’iy Intellekt kursi

Toʻliq Data Science + AI yoʻnalishi. 
mohirdev.uz

Onlayn darslar, videolar va mentorlik bo‘lishi mumkin.""")


@dp.message(F.text=="👨‍🏫Mentorlar")
async def mentor_reply(msg:Message):
    await msg.answer("Bizning mentorlarimiz!",reply_markup=mentorlar)


@dp.message(F.text=="📍Lokatsiyamiz")
async def back(msg:Message):
    await msg.answer_location(40.497366184584244, 68.76732053052318)
    await msg.answer("Mana bizni joylashuvimiz📍")

@dp.message(F.contact)
async def contact_handler(msg: Message):
     await msg.answer("Kontakt uchun rahmat!")


     name=msg.contact.first_name
     phone=msg.contact.phone_number

     text=f"""Ismi:{name}\nTelefono Raqami:{phone}"""

     await bot.send_message(ADMIN_ID,text)


# Run the bot
async def main() -> None:
    print("Bot ishladi...")
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
