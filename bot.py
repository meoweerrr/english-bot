import os
import asyncio
import random
from aiohttp import web
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart, CommandObject
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = "9114915949:AAEwQz1XuBCt1-OTTHPPN-AqbFx7L4_dFxQ"
SECRET_CODE = "it_secret_2026"

bot = Bot(token=TOKEN)
dp = Dispatcher()

VOCABULARY = {
    "Тема 1. Computer Age": [
        ("skill", "навык, умение"), ("literacy", "грамотность"), ("data", "данные"),
        ("to require", "требовать"), ("crucial", "решающий, крайне важный"),
        ("to succeed", "добиться успеха"), ("to surf the web", "серфить в интернете"),
        ("to store information", "хранить информацию"), ("software", "программное обеспечение"),
        ("network", "сеть"), ("to master", "овладеть, освоить"), ("application", "приложение"),
        ("benefit", "польза, преимущество"), ("to mute sound", "отключить звук"),
        ("to appear", "появляться"), ("to cut and paste", "вырезать и вставить"),
        ("to undo", "отменить действие"), ("screensaver", "заставка"),
        ("to remain idle", "простаивать"), ("to freeze", "зависать"),
        ("to crash", "аварийно завершаться"), ("to embed", "встраивать, внедрять"),
        ("to process data", "обрабатывать данные"), ("digital", "цифровой"),
        ("keyboard", "клавиатура"), ("to be addicted to", "быть зависимым от"),
        ("equipment", "оборудование"), ("to make back-up copies", "делать резервные копии"),
        ("cutting edge", "передовой"), ("recycle bin", "корзина")
    ],
    "Тема 2. Humans vs Computers": [
        ("to abuse technologies", "злоупотреблять технологиями"), ("worthy of", "достойный"),
        ("up-to-date", "современный, актуальный"), ("maintenance", "техническое обслуживание"),
        ("to repair", "ремонтировать"), ("to afford", "позволять себе"),
        ("to replace", "заменять"), ("to refuse", "отказываться"),
        ("loss of privacy", "потеря конфиденциальности"), ("disadvantage", "недостаток"),
        ("eyestrain", "напряжение глаз"), ("to ban", "запрещать"),
        ("awkward posture", "неудобная поза"), ("to adjust", "регулировать"),
        ("fuzzy image", "размытое изображение"), ("sharp image", "чёткое изображение")
    ],
    "Тема 3. Computer Basics": [
        ("laptop", "ноутбук"), ("powerful", "мощный"), ("wearable", "носимый (гаджет)"),
        ("portable", "портативный"), ("lightweight", "лёгкий"), ("to consist of", "состоять из"),
        ("storage", "хранилище, память"), ("memory capacity", "объём памяти"),
        ("performant", "производительный"), ("peripherals", "периферийные устройства"),
        ("resolution", "разрешение"), ("power consumption", "энергопотребление"),
        ("obsolete", "устаревший"), ("feature", "особенность, функция"),
        ("refresh rate", "частота обновления"), ("built-in", "встроенный"),
        ("to prevent", "предотвращать"), ("solution", "решение")
    ],
    "Тема 4. Hardware & I/O": [
        ("to plug", "подключать"), ("to unplug", "отключать от сети"), ("socket", "розетка"),
        ("to insert", "вставлять"), ("the battery is flat", "батарея разряжена"),
        ("to hit a key", "нажать клавишу"), ("wire", "провод"), ("floppy disk", "дискета"),
        ("loudspeakers", "динамики"), ("card reader", "кардридер"),
        ("scroll wheel", "колёсико прокрутки"), ("pointer", "указатель")
    ],
    "Тема 5. Storage Devices": [
        ("flash drive", "флеш-накопитель"), ("free space", "свободное место"),
        ("hard drive", "жёсткий диск"), ("external", "внешний"),
        ("to defragment", "дефрагментировать"), ("blank disc", "чистый диск"),
        ("beam", "луч"), ("to erase", "стирать"), ("to spin", "вращаться"),
        ("shock-resistant", "ударопрочный"), ("data loss", "потеря данных"),
        ("to damage", "повреждать"), ("non-volatile", "энергонезависимый")
    ],
    "Тема 6. Inside a Computer": [
        ("to upgrade", "модернизировать"), ("motherboard", "материнская плата"),
        ("fan", "вентилятор"), ("to cool", "охлаждать"), ("to overheat", "перегреваться"),
        ("PSU", "блок питания"), ("mains electricity", "электрическая сеть"),
        ("to troubleshoot", "устранять неисправности"), ("CPU", "центральный процессор"),
        ("connector", "разъём"), ("to carry out", "выполнять")
    ],
    "Тема 7. Software": [
        ("operating system", "операционная система"), ("GUI", "графический интерфейс"),
        ("to launch a program", "запускать программу"), ("user-friendly", "удобный для пользователя"),
        ("word processor", "текстовый процессор"), ("clipboard", "буфер обмена"),
        ("drop-down menu", "выпадающее меню"), ("to highlight", "выделять"),
        ("font", "шрифт"), ("lay-out", "макет, расположение"), ("to debug", "отлаживать"),
        ("spreadsheet", "электронная таблица"), ("cell", "ячейка"), ("on standby", "в режиме ожидания")
    ],
    "Тема 8. Troubleshooting": [
        ("error message", "сообщение об ошибке"), ("to flicker", "мерцать"),
        ("to fail", "выходить из строя"), ("corrupted", "повреждённый"),
        ("to reboot", "перезагружать"), ("to reinstall", "переустанавливать"),
        ("to sort out", "разбираться, устранять"), ("issue", "проблема, вопрос"),
        ("to persist", "сохраняться"), ("blank screen", "пустой/чёрный экран"),
        ("to hang up", "зависать")
    ],
    "Тема 9. Internet & Email": [
        ("to download", "скачивать"), ("to upload", "загружать на сервер"),
        ("ISP", "интернет-провайдер"), ("dial-up", "коммутируемое соединение"),
        ("broadband", "широкополосное соединение"), ("wireless", "беспроводное соединение"),
        ("router", "маршрутизатор"), ("junk email", "спам"), ("to interact", "взаимодействовать")
    ],
    "Тема 10. Netiquette": [
        ("proper behaviour", "правильное поведение"), ("common sense", "здравый смысл"),
        ("rude", "грубый"), ("to insult", "оскорблять"), ("cyberspace", "киберпространство"),
        ("to respect", "уважать"), ("acronym", "аббревиатура"), ("misunderstanding", "недопонимание"),
        ("to forward", "пересылать"), ("to treat", "относиться к кому-либо")
    ]
}

ALL_WORDS = [item for sublist in VOCABULARY.values() for item in sublist]
authorized_users = set()
user_data = {}

def get_user_stats(user_id):
    if user_id not in user_data:
        user_data[user_id] = {"score": 0, "streak": 0, "current_answer": None, "topic": "ALL"}
    return user_data[user_id]

def get_topics_keyboard():
    buttons = [[InlineKeyboardButton(text="🎲 Все темы (Микс)", callback_data="topic_ALL")]]
    for topic in VOCABULARY.keys():
        buttons.append([InlineKeyboardButton(text=topic, callback_data=f"topic_{topic}")])
    return InlineKeyboardMarkup(inline_keyboard=buttons)

async def send_question(chat_id: int, user_id: int):
    stats = get_user_stats(user_id)
    topic = stats["topic"]
    word_pool = ALL_WORDS if topic == "ALL" else VOCABULARY[topic]
    target_pair = random.choice(word_pool)
    en_to_ru = random.choice([True, False])
    if en_to_ru:
        question_word = target_pair[0]
        correct_answer = target_pair[1]
        wrong_pool = [w[1] for w in ALL_WORDS if w[1] != correct_answer]
        lang_hint = "🇬🇧 Переведи на русский:"
    else:
        question_word = target_pair[1]
        correct_answer = target_pair[0]
        wrong_pool = [w[0] for w in ALL_WORDS if w[0] != correct_answer]
        lang_hint = "🇷🇺 Переведи на английский:"
    options = random.sample(wrong_pool, 3) + [correct_answer]
    random.shuffle(options)
    stats["current_answer"] = correct_answer
    kb_buttons = []
    for opt in options:
        is_correct = "1" if opt == correct_answer else "0"
        kb_buttons.append([InlineKeyboardButton(text=opt, callback_data=f"ans_{is_correct}")])
    kb_buttons.append([InlineKeyboardButton(text="📚 Сменить тему", callback_data="change_topic")])
    keyboard = InlineKeyboardMarkup(inline_keyboard=kb_buttons)
    text = (
        f"🏆 Очки: <b>{stats['score']}</b> | 🔥 Серия: <b>{stats['streak']}</b>\n"
        f"📂 Тема: <i>{topic if topic != 'ALL' else 'Все темы'}</i>\n\n"
        f"{lang_hint}\n"
        f"👉 <b>{question_word}</b>"
    )
    await bot.send_message(chat_id, text, reply_markup=keyboard, parse_mode="HTML")

@dp.message(CommandStart())
async def cmd_start(message: types.Message, command: CommandObject):
    user_id = message.from_user.id
    if command.args == SECRET_CODE or user_id in authorized_users:
        authorized_users.add(user_id)
        get_user_stats(user_id)
        await message.answer(
            "👋 Привет! Добро пожаловать в тренажёр <b>English for IT Students</b>.\n"
            "Выбери тему из словарика, чтобы начать игру:",
            reply_markup=get_topics_keyboard(),
            parse_mode="HTML"
        )
    else:
        await message.answer("⛔ Доступ закрыт. Вход в этого бота возможен только по специальной пригласительной ссылке.")

@dp.callback_query(F.data.startswith("topic_"))
async def process_topic(callback: types.CallbackQuery):
    user_id = callback.from_user.id
    if user_id not in authorized_users:
        await callback.answer("Нет доступа!", show_alert=True)
        return
    topic = callback.data.replace("topic_", "")
    stats = get_user_stats(user_id)
    stats["topic"] = topic
    await callback.message.delete()
    await send_question(callback.message.chat.id, user_id)
    await callback.answer()

@dp.callback_query(F.data == "change_topic")
async def process_change_topic(callback: types.CallbackQuery):
    if callback.from_user.id not in authorized_users:
        return
    await callback.message.edit_text("Выбери новую тему:", reply_markup=get_topics_keyboard())
    await callback.answer()
@dp.callback_query(F.data.startswith("ans_"))
async def process_answer(callback: types.CallbackQuery):
    user_id = callback.from_user.id
    if user_id not in authorized_users:
        return
    stats = get_user_stats(user_id)
    is_correct = callback.data == "ans_1"
    correct_word = stats["current_answer"]
    if is_correct:
        stats["streak"] += 1
        bonus = 10 + (stats["streak"] * 2)
        stats["score"] += bonus
        result_text = f"✅ <b>Верно!</b> (+{bonus} очков)\n"
    else:
        stats["streak"] = 0
        result_text = f"❌ <b>Ошибка!</b> Правильный ответ: <b>{correct_word}</b>\n"
    await callback.message.edit_text(result_text, parse_mode="HTML")
    await send_question(callback.message.chat.id, user_id)
    await callback.answer()

async def handle(request):
    return web.Response(text="Bot is running!")

async def main():
    app = web.Application()
    app.router.add_get("/", handle)
    runner = web.AppRunner(app)
    await runner.setup()
    port = int(os.environ.get("PORT", 8080))
    site = web.TCPSite(runner, "0.0.0.0", port)
    await site.start()

    print("Бот запущен в облаке!")
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
