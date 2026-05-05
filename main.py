# -*- coding: utf-8 -*-
import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import Command

# ✅ Bot sozlamalari
BOT_TOKEN = "8614999893:AAFGT70yC8YmPvlWHkGBzynyGcLxDk9NjQg"
CHANNEL_ID = "@hasaniy_akademiyasi"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# --- KEYBOARDS ---

def get_sub_kb():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🔗 Obuna bo'lish", url="https://t.me/hasaniy_akademiyasi")],
        [InlineKeyboardButton(text="✅ Obunani tekshirish", callback_data="check_sub")]
    ])

def get_courses_kb():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="0 dan Qur'ongacha", callback_data="course_0_quron")],
        [InlineKeyboardButton(text="Tajvid va tas'hih", callback_data="course_tajvid")],
        [InlineKeyboardButton(text="Tabiiy ovoz va maqomat sirlari", callback_data="course_ovoz")]
    ])

def get_admin_kb(admin_url):
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="👤 Admin bilan bog'lanish", url=admin_url)],
        [InlineKeyboardButton(text="⬅️ Orqaga", callback_data="back_to_menu")]
    ])

# --- HANDLERS ---

@dp.message(Command("start"))
async def start_handler(message: types.Message):
    text = (
        "Assalomu alaykum!\n\n"
        "Hasaniy Online Akademiyasi rasmiy botiga xush kelibsiz.\n\n"
        "Sizga to'liq yordam bera olishim uchun avvalo Hasaniy Online Akademiyasining "
        "rasmiy telegram sahifasiga obuna bo'lishingiz kerak."
    )
    await message.answer(text, reply_markup=get_sub_kb())

@dp.callback_query(F.data == "check_sub")
async def check_subscription(callback: types.CallbackQuery):
    user_id = callback.from_user.id
    try:
        member = await bot.get_chat_member(chat_id=CHANNEL_ID, user_id=user_id)
        if member.status in ["member", "administrator", "creator"]:
            await callback.message.answer("🎉 Obunangiz tasdiqlandi!")
            await callback.message.answer("📚 Hozirda mavjud online kurslar:", reply_markup=get_courses_kb())
        else:
            await callback.answer("Siz hali obuna bo'lmagansiz! ❌", show_alert=True)
    except Exception:
        await callback.answer("Xatolik: Bot kanalga admin ekanligini tekshiring.", show_alert=True)

@dp.callback_query(F.data == "back_to_menu")
async def back_to_menu(callback: types.CallbackQuery):
    await callback.message.edit_text("📚 Hozirda mavjud online kurslar:", reply_markup=get_courses_kb())

# --- COURSE DETAILS ---

@dp.callback_query(F.data == "course_0_quron")
async def course_0_quron(callback: types.CallbackQuery):
    text = (
        "<b>ERKAKLAR UCHUN 👇</b>\n\n"
        "😇 <b>\"0 dan Qur'ongacha\"</b> — Qur'onni 0 dan o'rganish uchun mukammal xarita!\n\n"
        "Ushbu o'quv dasturi arab tili alifbosini mutlaqo bilmaydiganlar uchun maxsus ishlab chiqilgan. Kurs davomida siz:\n"
        "🔹 <b>Fonetik qoidalar:</b> Harflarning maxrajlarini aniq o'rganasiz.\n"
        "🔹 <b>Tizimli yondashuv:</b> Sodda harflardan murakkab so'zlargacha.\n"
        "🔹 <b>Tajvid asoslari:</b> Go'zal va to'g'ri o'qish qoidalari.\n\n"
        "🎓 <b>Darslar Ustoz Oxunjon Mumin tomonidan:</b>\n"
        "1. \"Individual + Guruh\": 600.000 so'm (1 oy)\n"
        "2. \"Premium Individual\": 6.000.000 so'm (1 oy)\n\n"
        "<b>AYOLLAR UCHUN 👇</b>\n"
        "🎓 <b>Darslar Ustoza Fotimai Zahro tomonidan:</b>\n"
        "1. \"Individual + Guruh\": 600.000 so'm (1 oy)\n\n"
        "📞 Bo'lib to'lash va chegirmalar uchun admin bilan bog'laning!"
    )
    await callback.message.edit_text(text, reply_markup=get_admin_kb("https://t.me/hasaniy_admin"), parse_mode="HTML")

@dp.callback_query(F.data == "course_tajvid")
async def course_tajvid(callback: types.CallbackQuery):
    text = (
        "<b>ERKAKLAR UCHUN 👇</b>\n\n"
        "✨ <b>\"Tajvid va Tas’hih\"</b> — Mukammal qiroat san’ati!\n\n"
        "Siz harflarni taniysiz, lekin ularni go'zal va qoidalarga muvofiq o'qishni istaysizmi?\n"
        "🔹 <b>Tajvid qoidalari:</b> G'unna, Idg'om, Mad va boshqalar.\n"
        "🔹 <b>Tas’hih:</b> Ustoz nazorati ostida xatolarni tuzatish.\n"
        "🔹 <b>Melodik mahorat:</b> Ovoz va nafasni boshqarish.\n\n"
        "🎓 <b>Darslar Ustoz Oxunjon Mumin tomonidan:</b>\n"
        "1. \"Individual + Guruh\": 600.000 so'm\n"
        "2. \"Premium Individual\": 6.000.000 so'm\n\n"
        "<b>AYOLLAR UCHUN 👇</b>\n"
        "🎓 <b>Darslar Ustoza Fotimai Zahro tomonidan:</b>\n"
        "1. \"Individual + Guruh\": 600.000 so'm"
    )
    await callback.message.edit_text(text, reply_markup=get_admin_kb("https://t.me/hasaniy_admin"), parse_mode="HTML")

@dp.callback_query(F.data == "course_ovoz")
async def course_ovoz(callback: types.CallbackQuery):
    text = (
        "<b>ERKAKLAR UCHUN 👇</b>\n\n"
        "🎶 <b>\"Tabiiy ovoz va Maqomat sirlari\"</b> — Ovoz imkoniyatlaringizni kashf eting!\n\n"
        "Biz sizga ovozni to'g'ri boshqarish va sharqona maqom jozibasini o'rgatamiz.\n"
        "🔹 Ovozning bo'g'ilishini bartaraf etish.\n"
        "🔹 Nafasni uzoq va barqaror ushlash mashqlari.\n"
        "🔹 Eng iste'dodli talabalarga jamoada ishlash imkoniyati.\n\n"
        "🎓 <b>Darslar Ustoz Abdulloh Hasaniy tomonidan:</b>\n"
        "1. \"Individual + Guruh\": 600.000 so'm\n"
        "2. \"Premium Individual\": 6.000.000 so'm\n"
        "3. \"Standart video darsliklar\": 200.000 so'm\n\n"
        "✨ Sizning ovozingiz — sizning eng kuchli asbobingiz!"
    )
    await callback.message.edit_text(text, reply_markup=get_admin_kb("https://t.me/hasaniy_administrator"), parse_mode="HTML")

async def main():
    print("Bot ishga tushdi...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        print("Bot to'xtatildi!")