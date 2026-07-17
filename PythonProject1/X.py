import os
import requests
import finnhub
from datetime import datetime
from telegram_bot import send_alert
import asyncio
import time
from zoneinfo import ZoneInfo
from dotenv import load_dotenv

load_dotenv()

last_id = 0




finnhub_client = finnhub.Client(api_key=os.getenv("FINNHUB"))

def message_format(headline, date, source):
    return (
        f"🚨 Breaking Forex News\n\n"
        f"📰 {headline}\n\n"
        f"🕒 {date}\n\n"
        f"🔗 Source: {source}"
    )




def latest_call():
    global last_id
    global check
    api_call = (finnhub_client.general_news('forex', min_id=-1))
    result = api_call[0]
    if last_id < result['id']:
        last_id = result['id']
        date = datetime.fromtimestamp(result['datetime'], tz=ZoneInfo("America/New_York"))
        message = message_format(result['headline'],date,result['source'])
        asyncio.run(send_alert(message))


while True:
    latest_call()
    time.sleep(30)












