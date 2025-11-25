# bot.py
import asyncio
import logging
from aiogram import Bot, Dispatcher
from config import TOKEN

from handlers.menu import router as menu_router
from handlers.test_state import router as test_router
from handlers.flows import router as flows_router

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def main():
    bot = Bot(token=TOKEN, parse_mode="HTML")
    dp = Dispatcher()

    dp.include_router(menu_router)
    dp.include_router(test_router)
    dp.include_router(flows_router)

    logger.info("Бот запущен...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
