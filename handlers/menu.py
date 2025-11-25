# handlers/menu.py
from aiogram import Router, types, F
from keyboards import main_menu
from aiogram.types import Message
from utils.logging_utils import save_chat_event

router = Router()

@router.message(F.text == "/start")
async def start_cmd(msg: Message):
    save_chat_event(msg.from_user.id, "command_start", msg.text or "/start")
    await msg.answer(
        "Привет! 👋 Я бот проекта «Эмотенсия».\n"
        "Выбери один из разделов:",
        reply_markup=main_menu()
    )

@router.message()
async def default_help(msg: Message):
    save_chat_event(msg.from_user.id, "message", msg.text or "")
    await msg.answer("Выбери раздел:", reply_markup=main_menu())
