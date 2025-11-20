from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

btn=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="IT Live haqida")],
    [KeyboardButton(text="📚Kurslar"),KeyboardButton(text="👨‍🏫Mentorlar")],
    [KeyboardButton(text="📞Biz bilan bog'lanish",request_contact=True),KeyboardButton(text="📍Lokatsiyamiz")],
],resize_keyboard=True)


kurslar=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Foundation📖"),KeyboardButton(text="Fronted📕")],
    [KeyboardButton(text="Backend🔖"),KeyboardButton(text="Robototexnika🤖")],
    [KeyboardButton(text="Kiberxavfsizlik🔐"),KeyboardButton(text="AI✈️")],
    [KeyboardButton(text="🔙Orqaga")]
])

mentorlar=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Ravshanbek Isorilov"),KeyboardButton(text="Asilbek Anorboyev")],
],resize_keyboard=True)
