from aiogram import Router
from handler import start


def setup_message_router():
    router = Router()
    router.include_router(start.router)

    return router