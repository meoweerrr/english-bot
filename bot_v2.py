import os
import asyncio
import random
from aiohttp import web
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart, CommandObject
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo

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
ROUND_LENGTH = 10
authorized_users = set()
user_data = {}

def get_user_stats(user_id):
    if user_id not in user_data:
        user_data[user_id] = {
            "total_score": 0, "round_score": 0, "streak": 0,
            "mode": "classic", "topic": "ALL", "q_num": 0, "correct_in_round": 0,
            "current_pair": None, "current_answer": None,
            "boss_hp": 100, "player_hp": 3, "round_words": []
        }
    return user_data[user_id]

def get_rank(score):
    if score < 150: return "🐣 Trainee (Стажёр)"
    if score < 400: return "💻 Junior IT Specialist"
    if score < 800: return "⚙️ Middle Engineer"
    if score < 1500: return "🚀 Senior Architect"
    return "👑 Cyber Tech Lead"

def get_hp_bar(hp):
    filled = max(0, hp // 10)
    return "🟩" * filled + "⬜" * (10 - filled) + f" {hp}/100 HP"

def get_modes_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🕹 ЗАПУСТИТЬ MINI APP", web_app=WebAppInfo(url="https://meoweerrr.github.io/english-bot/"))],
        [InlineKeyboardButton(text="⚔️ Битва с Кибер-Роботом (RPG)", callback_data="mode_boss")],
        [InlineKeyboardButton(text="📚 Классический перевод (10 слов)", callback_data="mode_classic")],
        [InlineKeyboardButton(text="💀 Выживание (10 слов, 1 жизнь)", callback_data="mode_survival")],
        [InlineKeyboardButton(text="✍️ Ввод слов вручную (10 слов)", callback_data="mode_typing")]
    ])

def get_topics_keyboard():
    buttons = [[InlineKeyboardButton(text="🎲 Все темы (Микс)", callback_data="topic_ALL")]]
    for topic in VOCABULARY.keys():
        buttons.append([InlineKeyboardButton(text=topic, callback_data=f"topic_{topic}")])
    buttons.append([InlineKeyboardButton(text="⬅️ Назад к выбору режима", callback_data="back_modes")])
    return InlineKeyboardMarkup(inline_keyboard=buttons)

async def finish_round(chat_id: int, user_id: int, title: str, bonus: int = 0, edit_msg: types.Message = None):
    stats = get_user_stats(user_id)
    if bonus > 0:
        stats["round_score"] += bonus
        stats["total_score"] += bonus

    summary = (
        f"{title}\n\n"
        f"📊 Верных ответов: <b>{stats['correct_in_round']} из {stats['q_num']}</b>\n"
        f"💰 Заработано за раунд: <b>+{stats['round_score']} баллов</b>"
        + (f" (вкл. бонус +{bonus})" if bonus > 0 else "") + "\n"
        f"🏦 Общий счёт: <b>{stats['total_score']}</b>\n"
        f"🎖 Твой ранг: {get_rank(stats['total_score'])}"
    )
    stats["current_answer"] = None
    if edit_msg:
        await edit_msg.edit_text(summary, reply_markup=get_modes_keyboard(), parse_mode="HTML")
    else:
        await bot.send_message(chat_id, summary, reply_markup=get_modes_keyboard(), parse_mode="HTML")
async def send_question(chat_id: int, user_id: int):
    stats = get_user_stats(user_id)
    mode = stats["mode"]
    topic = stats["topic"]

    if mode != "boss" and stats["q_num"] >= ROUND_LENGTH:
        perfect_bonus = 0
        if stats["correct_in_round"] == ROUND_LENGTH:
            perfect_bonus = 50 if mode == "survival" else 20
        await finish_round(chat_id, user_id, "🏁 <b>РАУНД ЗАВЕРШЁН!</b>", bonus=perfect_bonus)
        return

    stats["q_num"] += 1
    if not stats["round_words"]:
        word_pool = ALL_WORDS if topic == "ALL" else VOCABULARY[topic]
        stats["round_words"] = random.sample(word_pool, len(word_pool))
    target_pair = stats["round_words"].pop()
    stats["current_pair"] = target_pair

    en_word = target_pair[0]
    ru_word = target_pair[1]

    header = f"💰 Баллы раунда: <b>{stats['round_score']}</b> | 🔥 Серия: <b>{stats['streak']}</b>\n"
    if mode == "boss":
        hearts = "❤️" * stats["player_hp"] + "🖤" * (3 - stats["player_hp"])
        header += f"🤖 Кибер-Робот: {get_hp_bar(stats['boss_hp'])}\n🛡 Твоя броня: {hearts}\n"
    else:
        header += f"📍 Вопрос: <b>{stats['q_num']} из {ROUND_LENGTH}</b>\n"

    if mode == "typing":
        stats["current_answer"] = en_word.lower().strip()
        text = (
            f"{header}\n✍️ <b>Напиши английский термин в чат:</b>\n"
            f"👉 <b>{ru_word}</b>"
        )
        kb = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="🏳️ Завершить раунд", callback_data="back_modes")]])
        await bot.send_message(chat_id, text, reply_markup=kb, parse_mode="HTML")
        return

    en_to_ru = random.choice([True, False])
    if en_to_ru:
        question_word, correct_answer = en_word, ru_word
        wrong_pool = [w[1] for w in ALL_WORDS if w[1] != correct_answer]
        lang_hint = "🇬🇧 Переведи на русский:"
    else:
        question_word, correct_answer = ru_word, en_word
        wrong_pool = [w[0] for w in ALL_WORDS if w[0] != correct_answer]
        lang_hint = "🇷🇺 Переведи на английский:"

    options = random.sample(wrong_pool, 3) + [correct_answer]
    random.shuffle(options)
    stats["current_answer"] = correct_answer

    kb_buttons = [[InlineKeyboardButton(text=opt, callback_data=f"ans_{'1' if opt == correct_answer else '0'}")] for opt in options]
    kb_buttons.append([InlineKeyboardButton(text="⬅️ В меню режимов", callback_data="back_modes")])
    text = f"{header}\n{lang_hint}\n👉 <b>{question_word}</b>"
    await bot.send_message(chat_id, text, reply_markup=InlineKeyboardMarkup(inline_keyboard=kb_buttons), parse_mode="HTML")

@dp.message(CommandStart())
async def cmd_start(message: types.Message, command: CommandObject):
    user_id = message.from_user.id
    if command.args == SECRET_CODE or user_id in authorized_users:
        authorized_users.add(user_id)
        stats = get_user_stats(user_id)
        await message.answer(
            f"🎮 <b>IT English Arena</b>\n"
            f"🏦 Общий счёт: <b>{stats['total_score']}</b> | Ранг: {get_rank(stats['total_score'])}\n\n"
            f"Выбери игровой режим:",
            reply_markup=get_modes_keyboard(), parse_mode="HTML"
        )
    else:
        await message.answer("⛔ Доступ закрыт. Вход в этого бота возможен только по специальной пригласительной ссылке.")

@dp.callback_query(F.data == "back_modes")
async def back_to_modes(callback: types.CallbackQuery):
    if callback.from_user.id not in authorized_users:
        return
    stats = get_user_stats(callback.from_user.id)
    stats["current_answer"] = None
    await callback.message.edit_text(
        f"🎮 <b>Главное меню</b>\n🏦 Общий счёт: <b>{stats['total_score']}</b> | Ранг: {get_rank(stats['total_score'])}\n\nВыбери режим:",
        reply_markup=get_modes_keyboard(), parse_mode="HTML"
    )
    await callback.answer()

@dp.callback_query(F.data.startswith("mode_"))
async def select_mode(callback: types.CallbackQuery):
    user_id = callback.from_user.id
    if user_id not in authorized_users:
        return
    stats = get_user_stats(user_id)
    stats["mode"] = callback.data.replace("mode_", "")
    await callback.message.edit_text("📂 Отлично! Теперь выбери тему для раунда:", reply_markup=get_topics_keyboard())
    await callback.answer()

@dp.callback_query(F.data.startswith("topic_"))
async def select_topic(callback: types.CallbackQuery):
    user_id = callback.from_user.id
    if user_id not in authorized_users:
        return
    stats = get_user_stats(user_id)
    stats["topic"] = callback.data.replace("topic_", "")
    stats["round_score"] = 0
    stats["streak"] = 0
    stats["q_num"] = 0
    stats["correct_in_round"] = 0
    stats["boss_hp"] = 100
    stats["player_hp"] = 3
    stats["round_words"] = []

    await callback.message.delete()
    await send_question(callback.message.chat.id, user_id)
    await callback.answer()

async def handle_answer_result(chat_id: int, user_id: int, is_correct: bool, edit_msg: types.Message = None):
    stats = get_user_stats(user_id)
    mode = stats["mode"]
    pair = stats["current_pair"]
    correct_str = f"{pair[0]} — {pair[1]}"

    if is_correct:
        stats["streak"] += 1
        stats["correct_in_round"] += 1

        if mode == "classic":
            points = 10
        elif mode == "survival":
            points = 15
        elif mode == "typing":
            points = 25
        elif mode == "boss":
            is_crit = stats["streak"] >= 3
            points = 25 if is_crit else 15
            dmg = 30 if is_crit else 20
            stats["boss_hp"] = max(0, stats["boss_hp"] - dmg)

        stats["round_score"] += points
        stats["total_score"] += points
        res = f"✅ <b>Верно!</b> (+{points} баллов)"

        if mode == "boss":
            crit_text = " 💥 КРИТИЧЕСКИЙ УДАР!" if stats["streak"] >= 3 else ""
            res += f"\n⚔️ Урон Кибер-Роботу: <b>-{dmg} HP</b>{crit_text}"
            if stats["boss_hp"] == 0:
                await finish_round(chat_id, user_id, "🎉 <b>ПОБЕДА! Кибер-Робот уничтожен!</b>", bonus=50, edit_msg=edit_msg)
                return
    else:
        stats["streak"] = 0
        res = f"❌ <b>Ошибка!</b> Правильно: <b>{correct_str}</b>"

        if mode == "survival":
            await finish_round(chat_id, user_id, "💀 <b>ВЫЖИВАНИЕ ПРЕРВАНО!</b> Ошибка в этом режиме завершает раунд.", edit_msg=edit_msg)
            return
        if mode == "boss":
            stats["player_hp"] -= 1
            res += "\n🤖 Робот контратаковал! <b>-1 сердце</b>"
            if stats["player_hp"] <= 0:
                await finish_round(chat_id, user_id, "💥 <b>ПОРАЖЕНИЕ!</b> Кибер-Робот взломал систему.", edit_msg=edit_msg)
                return

    if edit_msg:
        await edit_msg.edit_text(res, parse_mode="HTML")
    else:
        await bot.send_message(chat_id, res, parse_mode="HTML")
    await send_question(chat_id, user_id)

@dp.callback_query(F.data.startswith("ans_"))
async def process_button_answer(callback: types.CallbackQuery):
    if callback.from_user.id not in authorized_users:
        return
    await handle_answer_result(callback.message.chat.id, callback.from_user.id, callback.data == "ans_1", callback.message)
    await callback.answer()

@dp.message(F.text)
async def process_text_answer(message: types.Message):
    user_id = message.from_user.id
    if user_id not in authorized_users:
        return
    stats = get_user_stats(user_id)
    if stats["mode"] == "typing" and stats["current_answer"]:
        user_ans = message.text.lower().strip()
        is_correct = (user_ans == stats["current_answer"])
        await handle_answer_result(message.chat.id, user_id, is_correct)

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
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
