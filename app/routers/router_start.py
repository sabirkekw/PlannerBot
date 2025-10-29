from aiogram import Router, F, types
from aiogram.filters.command import Command
from app.keyboards import keyboards

router = Router()

@router.message(Command('start'))
async def start(message: types.Message):
    keyboard = keyboards.start_kb()
    await message.answer('Привет!', reply_markup=keyboard)