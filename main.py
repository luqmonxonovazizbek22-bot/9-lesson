import asyncio
from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage

from handler import setup_message_router

API_TOKEN = "8419158485:AAGQk5jgjsCW9tffU3uOkUJFa2Q-so2CuYo"
bot = Bot(token=API_TOKEN)
storage = MemoryStorage()
dp = Dispatcher(storage=storage)


async def on_startup(dispatcher: Dispatcher):
    await bot.send_message(chat_id="5895667659",
                           text="Bot ishga tushdi")


async def main():
    handler_router = setup_message_router()
    dp.include_router(handler_router)

    await bot.delete_webhook(drop_pending_updates=True)

    await on_startup(dp)
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())
