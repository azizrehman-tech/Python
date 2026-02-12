# import os
# import requests
# import csv
# import time
# from datetime import datetime
# import schedule

# API_URL = "https://api.coingecko.com/api/v3/coins/markets"
# PARAMS={
#     'vs_currency':'usd',
#     'order':'market_cap_desc',
#     'per_page':100,
#     'page':1,
#     'sparkline':'false'
# }
# CSV_FILE = 'crypto_data.csv'

# def fetch_crypto_data():
#     try:
#         response=requests.get(API_URL,params=PARAMS)
#         response.raise_for_status()
#         return response.json()
#     except requests.RequestException as e:
#         print(f"Error fetching data: {e}")
#         return []


# def save_to_csv(data):
#     file_exits=os.path.isfile(CSV_FILE)

#     with open(CSV_FILE,"a",newline="",encoding="utf-8")as f:
#         writer=csv.writer(f)
#         if not file_exits:
#             writer.writerow(["timestamp","coin","price"])
#         timestamp=datetime.now().strftime("%Y-%m-%d %H-%M-%S")
#         for coin in data:
#             writer.writerow([timestamp,coin['id'],coin['current_price']])
#     print("✅ data saved to csv")

# def job():
#     print("Fetching live crypto data....")
#     data=fetch_crypto_data()
#     if data:
#         save_to_csv(data)
#     else:
#         print("No data fetched.")

# schedule.every().day.at("10:00").do(job)
# while True:
#     schedule.run_pending()
#     time.sleep(50)

        
    
