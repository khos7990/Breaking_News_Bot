import asyncio
from telegram_bot import send_alert


asyncio.run(
    send_alert(" Test alert from my trading app")
)