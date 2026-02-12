import requests
from bs4 import BeautifulSoup
import csv
from matplotlib import pyplot as plt
from datetime import datetime
import os

API_URL = "https://api.coingecko.com/api/v3/coins/markets"

PARAMS={
    'vs_currency':'usd',
    'order':'market_cap_desc',
    'per_page':100,
    'page':1,
    'sparkline':'false'
}
CSV_FILE = 'crypto_data.csv'

def fetc_crypto_data():
    response=requests.get(API_URL,params=PARAMS,timeout=10)
    return response.json()

def save_to_csv(data):
    file_exit=os.path.isfile(CSV_FILE)

    with open(CSV_FILE,"a",newline="",encoding="utf-8") as f:
        writer=csv.writer(f)
        if not file_exit:
            writer.writerow(["timestamp","coin","price"])
        timestamp=datetime.now().strftime("%Y-%m-%d %H-%M-%S")
        for coin in data:
            writer.writerow([timestamp,coin['id'],coin['current_price']])
    print(f"Data saved to {CSV_FILE}")

def plot_graph(coin_id):
    times=[]
    prices=[]
    with open(CSV_FILE,"r",newline="",encoding="utf-8") as f:
        reader=csv.DictReader(f)
        for row in reader:
            if row['coin']==coin_id:
                times.append(row['timestamp'])
                prices.append(float(row['price']))
    
    if not times:
        print(f"No data found for {coin_id}")
        return
    
    plt.figure(figsize=(10,5))
    plt.plot(times,prices,marker='o')
    plt.title(f'Price Trend of {coin_id.capitalize()}')
    plt.xlabel('Time')
    plt.ylabel('Price (USD)')
    plt.grid()
    plt.tight_layout()
    plt.show()

def main():
    print("Fetching live crypto data....")
    data=fetc_crypto_data()
    save_to_csv(data)
    print("-" * 30)
    for coin in data:
        print(f"{coin['id']} - ${coin['current_price']}")
    print("-" * 30)
    choice = input("Enter the coinname to get graph: ").strip().lower()

    if choice:
        plot_graph(choice)


if __name__ == "__main__":
    main()



    

