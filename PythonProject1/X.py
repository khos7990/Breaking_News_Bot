import os
import requests
import finnhub
from datetime import datetime

from dotenv import load_dotenv

load_dotenv()

finnhub_client = finnhub.Client(api_key=os.getenv("FINNHUB"))

response = (finnhub_client.general_news('forex', min_id=0))

today_date = datetime.now().date()


for i in response:
    unixdate = (i['datetime'])
    date = datetime.fromtimestamp(unixdate)
    if str(date)[:10] == str(today_date):
        headline = (i['headline'])
        source = (i['source'])
        print(headline)
        print(date)
        print(source)
        print('-------------------')