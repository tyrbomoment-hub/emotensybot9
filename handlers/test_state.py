# handlers/test_state.py
from aiogram import Router, types, F
from aiogram.fsm.context import FSMContext
from keyboards import answer_buttons, after_result_buttons_low
from utils.messages import QUESTIONS
from utils.score_logic import get_result_text
from states import TestState
from utils.logging_utils import save_chat_event

router = Router()

# вопросы, у которых высокий выбор = лучше (нужно инвертировать)
# индексы: 7,8,9 (в массиве QUESTIONS: 0..9)
POSITIVE_QUESTIONS = {7, 8, 9}

@router.callback_query(F.data == "start_test")
async def start_test(cb: types.CallbackQuery, state: FSMContext):
    # Логируем начало теста
    save_chat_event(cb.from_user.id, "start_test", "Тест стартовал")
    await state.set_data({"score": 0, "q": 0})
    await state.set_state(TestState.q1)
    await cb.message.edit_text(QUESTIONS[0], reply_markup=answer_buttons())
    await cb.answer()

@router.callback_query(F.data.startswith("ans_"))
async def process_answer(cb: types.CallbackQuery, state: FSMContext):
    # получаем текущее состояние
    data = await state.get_data() or {}
    score = data.get("score", 0)
    q = data.get("q", 0)  # сколько вопросов уже отвечено

    # извлечь выбранное значение
    try:
        raw = int(cb.data.split("_")[1])
    except:
        raw = 0

    # индекс текущего вопроса в TERMS: q (0-based)
    current_index = q  # т.к. q — количество уже отвеченных, текущий — q (до инкремента)

    # если это позитивный вопрос (высокое значение = хорошо), инвертируем:
    if current_index in POSITIVE_QUESTIONS:
        value = 3 - raw
    else:
        value = raw

    score += value
    q += 1
    await state.update_data(score=score, q=q)

    # Логируем ответ
    save_chat_event(cb.from_user.id, "test_answer", f"q={current_index}, raw={raw}, value={value}, total_score={score}")

    if q < 10:
        await state.set_state(getattr(TestState, f"q{q+1}"))
        await cb.message.edit_text(QUESTIONS[q], reply_markup=answer_buttons())
        await cb.answer()
    else:
        await state.set_state(TestState.result)
        result_text = get_result_text(score)
        await cb.message.edit_text(
            f"Тест завершён!\n\nТвои баллы: {score} (чем больше — тем выше уровень напряжения)\n\n{result_text}",
            reply_markup=after_result_buttons_low()
        )
        # Логируем финал теста
        save_chat_event(cb.from_user.id, "test_finished", f"score={score}")
        await cb.answer()

@router.callback_query(F.data == "again")
async def again_test(cb: types.CallbackQuery, state: FSMContext):
    await start_test(cb, state)
