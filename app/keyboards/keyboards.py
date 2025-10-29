from aiogram.types import ReplyKeyboardMarkup
from aiogram.utils.keyboard import ReplyKeyboardBuilder

def get_yes_no_kb() -> ReplyKeyboardMarkup:
    kb = ReplyKeyboardBuilder()
    kb.button(text="Да")
    kb.button(text="Нет")
    kb.adjust(2)
    return kb.as_markup(resize_keyboard=True)

def start_kb() -> ReplyKeyboardMarkup:
    kb = ReplyKeyboardBuilder()
    kb.button(text='Расписание')
    kb.button(text='Финансы')
    kb.button(text='Помощь')
    kb.adjust(3)
    return kb.as_markup(resize_keyboard=True)

def schedule_kb() -> ReplyKeyboardMarkup:
    kb = ReplyKeyboardBuilder()
    kb.button(text='Добавить задачу')
    kb.button(text='Удалить задачу')
    kb.button(text='Посмотреть расписание')
    kb.button(text='Назад')
    kb.adjust(2)
    return kb.as_markup(resize_keyboard=True)
