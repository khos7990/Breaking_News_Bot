import os
import requests
import finnhub
from datetime import datetime
from telegram_bot import send_alert
import asyncio
import time

from dotenv import load_dotenv

load_dotenv()

last_id = 0




finnhub_client = finnhub.Client(api_key=os.getenv("FINNHUB"))


def latest_call():
    global last_id
    global check
    api_call = (finnhub_client.general_news('forex', min_id=-1))
    result = api_call[0]
    if last_id < result['id']:
        last_id = result['id']
        asyncio.run(send_alert(result['headline']))


while True:
    latest_call()
    time.sleep(30)












