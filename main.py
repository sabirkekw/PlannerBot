from aiogram import Bot, Dispatcher
import asyncio
from dotenv import load_dotenv
from os import getenv
from app.routers import router_tasks, router_start


load_dotenv()
BOT_TOKEN = getenv("BOT_TOKEN")

async def main():
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    dp.include_routers(router_tasks.router, router_start.router)

    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())