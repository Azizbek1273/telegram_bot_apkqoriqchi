import asyncio
import html
import logging

from aiogram import Bot, Dispatcher, F
from aiogram.enums import ParseMode
from aiogram.types import Message
from aiogram.filters import Command

TOKEN = "9212123140:AAGd1wV5TcU90mUuJ-7y_wlJDi5NFPfK0Xc"  # tokenni hech kimga bermang
TAQIQLANGAN = (".apk", ".apks", ".xapk", ".apkm")
APK_MIME = "application/vnd.android.package-archive"

dp = Dispatcher()

@dp.message(Command("start"))
async def start(message: Message):
    await message.answer("Bot ishlayapti")

@dp.message(F.chat.type.in_({"group", "supergroup"}), F.document)
@dp.edited_message(F.chat.type.in_({"group", "supergroup"}), F.document)
async def apk_tekshir(message: Message):
    nom = (message.document.file_name or "").lower().rstrip(" .")
    if not (nom.endswith(TAQIQLANGAN) or message.document.mime_type == APK_MIME):
        return

    try:
        await message.delete()
    except Exception as xato:
        logging.warning("O'chirib bo'lmadi: %s", xato)
        return

    if message.sender_chat:
        ism = html.escape(message.sender_chat.title or "Foydalanuvchi")
    else:
        ism = html.escape(message.from_user.full_name)

    ogohlantirish = await message.answer(
        f"⚠️ {ism}, guruhga APK fayl yuborish taqiqlangan!",
        parse_mode=ParseMode.HTML,
    )
    await asyncio.sleep(4)
    await ogohlantirish.delete()


async def main():
    print("bot iwladi")
    logging.basicConfig(level=logging.INFO)
    await dp.start_polling(Bot(TOKEN))


if __name__ == "__main__":
    asyncio.run(main())
