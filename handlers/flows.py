# handlers/flows.py
from aiogram import Router, types, F
from aiogram.fsm.context import FSMContext
from aiogram.types import FSInputFile
from keyboards import (
    main_menu, art_choices, art_start_kb, art_drawing_kb, med_choices,
    med_ready_kb, med_done_kb, breath_choices, breath_done_kb,
    grounding_kb, music_choices, psych_kb, emergency_kb, how_now_buttons,
    answer_buttons, after_result_buttons_low
)
from utils.messages import ART_TEXTS, MED_TEXTS, BREATH_TEXTS, GROUND_TEXT, PSYCH_TEXT, EMERGENCY_TEXT
from utils.logging_utils import save_chat_event
import config

router = Router()  # <--- обязательно на верхнем уровне

# ----------------- Главное меню -----------------
@router.callback_query(F.data == "back_to_menu")
async def back_to_menu(cb: types.CallbackQuery):
    save_chat_event(cb.from_user.id, "callback", "back_to_menu")
    await cb.message.edit_text("Возвращаю в меню:", reply_markup=main_menu())
    await cb.answer()

# ----------------- Арт-практики -----------------
@router.callback_query(F.data == "art_menu")
async def art_menu(cb: types.CallbackQuery):
    save_chat_event(cb.from_user.id, "callback", "art_menu")
    await cb.message.edit_text(
        "Вот арт-практики, которые помогут тебе прямо сейчас:",
        reply_markup=art_choices()
    )
    await cb.answer()

@router.callback_query(F.data == "art_color")
async def art_color(cb: types.CallbackQuery):
    save_chat_event(cb.from_user.id, "callback", "art_color")
    await cb.message.edit_text(
        ART_TEXTS["art_color_intro"],
        reply_markup=art_start_kb()
    )
    await cb.answer()

@router.callback_query(F.data == "art_start")
async def art_start(cb: types.CallbackQuery):
    save_chat_event(cb.from_user.id, "callback", "art_start")
    await cb.message.edit_text(
        "Теперь открой глаза и начни переносить на бумагу то, что увидел и почувствовал.\n\n"
        "Используй любые цвета, линии, формы — здесь нет правильного или неправильного. Рисуй так, как движется твоё состояние.",
        reply_markup=art_drawing_kb()
    )
    await cb.answer()

@router.callback_query(F.data == "drawing_done")
async def drawing_done(cb: types.CallbackQuery):
    save_chat_event(cb.from_user.id, "callback", "drawing_done")
    await cb.message.edit_text("Отличная работа! 💛 Как ты чувствуешь себя сейчас?", reply_markup=how_now_buttons())
    await cb.answer()

# ----------------- Медитации -----------------
@router.callback_query(F.data == "med_short")
async def med_short(cb: types.CallbackQuery, state: FSMContext):
    await state.clear()  # сброс всех состояний
    save_chat_event(cb.from_user.id, "callback", "med_short")

    await cb.message.edit_text(
        "Начинаем короткую медитацию. Расслабьтесь и слушайте аудио.",
        reply_markup=med_done_kb()
    )

    audio_path = config.AUDIO_FILE_PATH
    try:
        file = FSInputFile(audio_path)
        await cb.message.answer_audio(file, caption="Медитация — короткая версия")
        save_chat_event(cb.from_user.id, "meditation_played", audio_path)
    except Exception as e:
        await cb.message.answer("Не удалось отправить аудио-медитацию (файл).")
        save_chat_event(cb.from_user.id, "error", f"med_short send_audio error: {e}")

    await cb.answer()

@router.callback_query(F.data.startswith("med_"))
async def med_choices_handler(cb: types.CallbackQuery):
    key = cb.data
    save_chat_event(cb.from_user.id, "callback", key)
    if key in MED_TEXTS:
        await cb.message.edit_text(MED_TEXTS[key], reply_markup=med_done_kb())
    else:
        await cb.message.edit_text("Выбрана медитация.", reply_markup=med_ready_kb())
    await cb.answer()

@router.callback_query(F.data == "med_ready")
async def med_ready(cb: types.CallbackQuery, state: FSMContext):
    await state.clear()
    save_chat_event(cb.from_user.id, "callback", "med_ready")

    audio_path = config.AUDIO_FILE_PATH
    try:
        file = FSInputFile(audio_path)
        await cb.message.answer_audio(file, caption="▶️ Начинаю медитацию")
        save_chat_event(cb.from_user.id, "meditation_played", audio_path)
    except Exception as e:
        await cb.message.answer("Не удалось отправить аудио-медитацию (файл).")
        save_chat_event(cb.from_user.id, "error", f"med_ready send_audio error: {e}")

    await cb.message.edit_text("Медитация запущена. Когда закончишь — нажми «Я закончил».", reply_markup=med_done_kb())
    await cb.answer()

@router.callback_query(F.data == "med_done")
async def med_done(cb: types.CallbackQuery):
    save_chat_event(cb.from_user.id, "callback", "med_done")
    await cb.message.edit_text("Как ты чувствуешь себя сейчас?", reply_markup=how_now_buttons())
    await cb.answer()

# ----------------- Дыхательные практики -----------------
@router.callback_query(F.data == "breath_menu")
async def breath_menu(cb: types.CallbackQuery):
    save_chat_event(cb.from_user.id, "callback", "breath_menu")
    await cb.message.edit_text("Выбери дыхательную технику:", reply_markup=breath_choices())
    await cb.answer()

@router.callback_query(F.data.startswith("breath_"))
async def breath_handler(cb: types.CallbackQuery):
    key = cb.data
    save_chat_event(cb.from_user.id, "callback", key)
    text = BREATH_TEXTS.get(key, "Инструкция по дыханию.")
    await cb.message.edit_text(text, reply_markup=breath_done_kb())
    await cb.answer()

@router.callback_query(F.data == "breath_done")
async def breath_done(cb: types.CallbackQuery):
    save_chat_event(cb.from_user.id, "callback", "breath_done")
    await cb.message.edit_text("Как ты чувствуешь себя сейчас?", reply_markup=how_now_buttons())
    await cb.answer()

# ----------------- Grounding -----------------
@router.callback_query(F.data == "grounding")
async def grounding(cb: types.CallbackQuery):
    save_chat_event(cb.from_user.id, "callback", "grounding")
    await cb.message.edit_text(GROUND_TEXT, reply_markup=grounding_kb())
    await cb.answer()

@router.callback_query(F.data == "ground_done")
async def ground_done(cb: types.CallbackQuery):
    save_chat_event(cb.from_user.id, "callback", "ground_done")
    await cb.message.edit_text("Как ты чувствуешь себя сейчас?", reply_markup=how_now_buttons())
    await cb.answer()

# ----------------- Музыка -----------------
@router.callback_query(F.data == "music_focus")
async def music_focus(cb: types.CallbackQuery):
    save_chat_event(cb.from_user.id, "callback", "music_focus")
    await cb.message.edit_text("Выбери трек для прослушивания:", reply_markup=music_choices())
    await cb.answer()

# ----------------- Психолог / Экстренные -----------------
@router.callback_query(F.data == "psych_menu")
async def psych_menu(cb: types.CallbackQuery):
    save_chat_event(cb.from_user.id, "callback", "psych_menu")
    await cb.message.edit_text(PSYCH_TEXT, reply_markup=psych_kb())
    await cb.answer()

@router.callback_query(F.data == "write_psych")
async def write_psych(cb: types.CallbackQuery, state: FSMContext):
    save_chat_event(cb.from_user.id, "callback", "write_psych")
    await cb.message.edit_text(
        "Пожалуйста, напиши короткое анонимное сообщение для психолога.\n\n"
        "Отправь текст прямо в чат или нажми «Вернуться в меню».",
        reply_markup=main_menu()
    )
    await state.set_state("waiting_for_psych_message")
    await cb.answer()

# Обработка сообщений психологу
@router.message()
async def capture_psych_message(msg: types.Message, state: FSMContext):
    current = await state.get_state()
    if current == "waiting_for_psych_message":
        text = msg.text.strip()
        save_chat_event(msg.from_user.id, "psych_message", text)
        if len(text) < 3:
            await msg.answer(
                "Сообщение слишком короткое. Напиши чуть подробнее или нажми «Вернуться в меню».",
                reply_markup=main_menu()
            )
            return
        await msg.answer("Готово. Твоё сообщение отправлено психологу анонимно 💛", reply_markup=main_menu())
        await state.clear()

@router.callback_query(F.data == "emergency")
async def emergency(cb: types.CallbackQuery):
    save_chat_event(cb.from_user.id, "callback", "emergency")
    await cb.message.edit_text(EMERGENCY_TEXT, reply_markup=emergency_kb())
    await cb.answer()
