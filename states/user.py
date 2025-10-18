from aiogram.fsm.state import StatesGroup, State


class UserState(StatesGroup):
    name = State()
    phone_number = State()
    yonalish = State()