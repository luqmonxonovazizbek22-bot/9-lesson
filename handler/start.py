from aiogram import types, Router, F
from aiogram.filters import Command, StateFilter
from aiogram.fsm.context import FSMContext

from keyboard.default_keyboard import main_keyboard
from states.user import UserState

router = Router()
photo_logo = "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQ4okncbKk-ZowS9BVJt0yxpcJ1McUduk2iLQ&s"

@router.message(Command("start"))
async def send_message(message: types.Message):
    await message.answer(text="Foydalanovchidan ma'lumot",
                         reply_markup=main_keyboard())


@router.message(F.text == "User")
async def send_message(message: types.Message, state: FSMContext):
    await message.answer(text="Ismingizni kiriting",
                         reply_markup=main_keyboard())
    await state.set_state(UserState.name)


@router.message(StateFilter(UserState.name))
async def send_message(message: types.Message, state: FSMContext):
    await state.update_data(name=message.text)
    await message.answer(text="""🕔Yosh:
    
Yoshingizni kiriting?
Masalan 19""")
    await state.set_state(UserState.phone_number)


@router.message(StateFilter(UserState.phone_number))
async def send_message(message: types.Message, state: FSMContext):
    await state.update_data(name=message.text)
    await message.answer(text="""🕔Yosh:

Yoshingizni kiriting?
Masalan 19""")
    await state.set_state(UserState.phone_number)


@router.message(StateFilter(UserState.phone_number))
async def send_message(message: types.Message, state: FSMContext):
    await state.update_data(phone_number=message.text)
    await message.answer(text="""📚Texnologiya:
Talab qilinadigan texnologiyalarni kiriting?
Texnologiya nomlarini vergul bilan ajrating. Masalan,
Java, C++, C#""")
    await state.set_state(UserState.yonalish)




@router.message(StateFilter(UserState.gmail))
async def send_message(message: types.Message, state: FSMContext):
    data = await state.get_data()
    name = data.get("name")
    phone_number = data.get("phone_number")
    gmail = message.text

    await message.answer(
                               text=f"""{name}ning telefon raqami {phone_number}, \n
Elektron pochta : {gmail}""")

    await state.clear()

