# keyboards.py
from aiogram.utils.keyboard import InlineKeyboardBuilder

# --- Вспомогательная кнопка возврата в меню ---
def _menu_button(kb: InlineKeyboardBuilder):
    kb.button(text="Вернуться в меню ⬅️", callback_data="back_to_menu")

# --- Главное меню ---
def main_menu():
    kb = InlineKeyboardBuilder()
    kb.button(text="Определить своё состояние 🧠", callback_data="start_test")
    kb.button(text="Дыхательные упражнения 🫁", callback_data="breath_menu")
    kb.button(text="Арт-терапия 🎨", callback_data="art_menu")
    kb.button(text="Связаться с психологом 🧑‍⚕️", callback_data="psych_menu")
    kb.adjust(1)
    return kb.as_markup()

# --- Кнопки для ответов теста ---
def answer_buttons():
    kb = InlineKeyboardBuilder()
    kb.button(text="0", callback_data="ans_0")
    kb.button(text="1", callback_data="ans_1")
    kb.button(text="2", callback_data="ans_2")
    kb.button(text="3", callback_data="ans_3")
    kb.adjust(4)
    _menu_button(kb)
    return kb.as_markup()

# --- Кнопки после низкого результата теста ---
def after_result_buttons_low():
    kb = InlineKeyboardBuilder()
    kb.button(text="Арт-практика «Цвет настроения» 🎨", callback_data="art_color")
    kb.button(text="Короткая медитация 🧘", callback_data="med_short")
    kb.button(text="Музыка для фокуса 🎧", callback_data="music_focus")
    kb.button(text="Продолжить тесты 📊", callback_data="again")
    kb.adjust(1)
    _menu_button(kb)
    return kb.as_markup()

# --- Арт-практики ---
def art_choices():
    kb = InlineKeyboardBuilder()
    kb.button(text="Арт-практика «Цвет настроения» 🎨", callback_data="art_color")
    kb.button(text="Короткая медитация 🧘", callback_data="med_short")
    kb.button(text="Музыка для фокуса 🎧", callback_data="music_focus")
    kb.adjust(1)
    _menu_button(kb)
    return kb.as_markup()

def art_start_kb():
    kb = InlineKeyboardBuilder()
    kb.button(text="Начать рисовать 🎨", callback_data="art_start")
    kb.adjust(1)
    _menu_button(kb)
    return kb.as_markup()

def art_drawing_kb():
    kb = InlineKeyboardBuilder()
    kb.button(text="Я закончил ✍️", callback_data="drawing_done")
    kb.adjust(1)
    _menu_button(kb)
    return kb.as_markup()

# --- Медитации ---
def med_choices():
    kb = InlineKeyboardBuilder()
    kb.button(text="Короткая медитация 🧘", callback_data="med_short")
    kb.button(text="Длинная медитация 🧘‍♂️", callback_data="med_long")
    kb.adjust(1)
    _menu_button(kb)
    return kb.as_markup()

def med_ready_kb():
    kb = InlineKeyboardBuilder()
    kb.button(text="▶️ Начать медитацию", callback_data="med_ready")
    kb.adjust(1)
    _menu_button(kb)
    return kb.as_markup()

def med_done_kb():
    kb = InlineKeyboardBuilder()
    kb.button(text="Я закончил 🛑", callback_data="med_done")
    kb.adjust(1)
    _menu_button(kb)
    return kb.as_markup()

# --- Дыхательные практики ---
def breath_choices():
    kb = InlineKeyboardBuilder()
    kb.button(text="Глубокое дыхание 🫁", callback_data="breath_deep")
    kb.button(text="Диафрагмальное дыхание 🌬️", callback_data="breath_diaphragm")
    kb.adjust(1)
    _menu_button(kb)
    return kb.as_markup()

def breath_done_kb():
    kb = InlineKeyboardBuilder()
    kb.button(text="Я закончил 🛑", callback_data="breath_done")
    kb.adjust(1)
    _menu_button(kb)
    return kb.as_markup()

# --- Grounding ---
def grounding_kb():
    kb = InlineKeyboardBuilder()
    kb.button(text="Начать упражнение 🟢", callback_data="grounding")
    kb.adjust(1)
    _menu_button(kb)
    return kb.as_markup()

# --- Музыка ---
def music_choices():
    kb = InlineKeyboardBuilder()
    kb.button(text="Calm Ambient — Soft Clouds", url="https://www.youtube.com/watch?v=lkUuCgNkSsk&list=RDlkUuCgNkSsk&start_radio=1")
    kb.button(text="Deep Breathing — Slow Air", url="https://www.youtube.com/watch?v=UK3evBQkeEU")
    kb.button(text="Emotional Release — Piano Flow", url="https://www.youtube.com/watch?v=fgwuNvAr2-0&list=RDfgwuNvAr2-0&start_radio=1")
    kb.button(text="Включить белый шум", url="https://www.youtube.com/watch?v=6tHY-NUw6j0")
    kb.adjust(1)
    _menu_button(kb)
    return kb.as_markup()

# --- Психолог / Экстренные кнопки ---
def psych_kb():
    kb = InlineKeyboardBuilder()
    kb.button(text="Написать психологу ✉️", callback_data="write_psych")
    kb.adjust(1)
    _menu_button(kb)
    return kb.as_markup()

def emergency_kb():
    kb = InlineKeyboardBuilder()
    kb.button(text="Экстренная помощь 🚨", callback_data="emergency")
    kb.adjust(1)
    _menu_button(kb)
    return kb.as_markup()

# --- Состояние «Как сейчас» ---
def how_now_buttons():
    kb = InlineKeyboardBuilder()
    kb.button(text="Лучше 🙂", callback_data="feel_better")
    kb.button(text="Так же 😐", callback_data="feel_same")
    kb.button(text="Хуже 🙁", callback_data="feel_worse")
    kb.adjust(3)
    _menu_button(kb)
    return kb.as_markup()
