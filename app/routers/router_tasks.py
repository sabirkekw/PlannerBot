from aiogram import Router, F, types
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from aiogram.filters.command import Command
from app.keyboards import keyboards

router = Router()

class Schedule(StatesGroup):
    choose_action = State()
    choose_date = State()
    # if creating task
    choose_task_name = State()
    # if deleting task
    choose_task_number_todelete = State()

@router.message(F.text.lower() == 'расписание')
async def schedule(message: types.Message, state: FSMContext):
    keyboard = keyboards.schedule_kb()
    await message.answer("Выберите действие: ", reply_markup=keyboard)
