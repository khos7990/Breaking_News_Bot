import os
import requests
import finnhub
from datetime import datetime, UTC

from telegram._passport import data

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
        f"📰 {headline}\n\n"
        f"🕒 {date}\n\n"
        f"🔗 Source: {source}"
    )

# def market_aux_api_call ():
#     BaseUrl = "https://api.marketaux.com/v1/news/all?"
#     date_parameter = (str(datetime.now(UTC))[:19]).replace(" ", "T")
#     print(date_parameter)
#     API_TOKEN = os.getenv("MARKET_AUX")
#     API_URL = f"{BaseUrl}countries=us&filter_entities=true&limit=10&published_before={date_parameter}&api_token={API_TOKEN}"
#     response = requests.get(API_URL).json()
#     response_new = (response['data'])
#     print(response_new)
#     for article in response_new:
#         message = message_format(article['title'], article['published_at'], article['source'] + 'market-aux')
#         asyncio.run(send_alert(message))



def latest_call():
    global last_id
    global check
    api_call = (finnhub_client.general_news('forex', min_id=-1))
    result = api_call[0]
    if last_id < result['id']:
        last_id = result['id']
        date = datetime.fromtimestamp(result['datetime'], tz=ZoneInfo("America/New_York"))
        message = message_format(result['headline'],str(date)[:19],result['source'])
        asyncio.run(send_alert(message))

# counter = 60
while True:
    latest_call()
    # if counter == 60:
    #     market_aux_api_call()
    #     counter = 0
    # counter +=1
    time.sleep(30)














