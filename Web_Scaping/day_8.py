import os
import csv
import requests
from datetime import datetime
import sqlite3
import time


API_URL = "https://api.coingecko.com/api/v3/coins/markets"

PARAMS = {
    'vs_currency': 'usd',
    'order': 'market_cap_desc',
    'per_page':10,
    'page':1,
    'sparkline':False
}

DB_FILE = 'crypto_data.db'

def fetch_crypto_data():
    try:
        response = requests.get(API_URL, params=PARAMS, timeout=10)
        return response.json()
    except requests.RequestException as e:
        print(f"Error fetching data: {e}")
        return []
    
def create_table():
    connect=sqlite3.connect(DB_FILE)
    cursor=connect.cursor()
    cursor.execute(''' CREATE TABLE IF NOT EXISTS crypto_prices (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp TEXT,
    coin TEXT,
    price REAL)
''')
    connect.commit()
    connect.close()

def save_to_db(data):
    connect=sqlite3.connect(DB_FILE)
    cursor=connect.cursor()
    timestamp=datetime.now().strftime("%Y-%m-%d %H-%M-%S")
    for coin in data:
        cursor.execute('''INSERT INTO crypto_prices (timestamp,coin,price)
        VALUES (?,?,?)''',(timestamp,coin['id'],coin['current_price']))
    connect.commit()
    connect.close()
    print(f"Data saved to {DB_FILE}")

def search_coin(coin_name):
    connect=sqlite3.connect(DB_FILE)
    cursor=connect.cursor()
    cursor.execute('''SELECT timestamp,price FROM crypto_prices
    WHERE coin=? ORDER BY timestamp DESC LIMIT 1''',(coin_name,))
    result=cursor.fetchone()
    connect.close()
    if result:
        print(f"Latest price of {coin_name}: ${result[1]} at {result[0]}")
    else:
        print(f"No data found for {coin_name}")

def main():
    create_table()
    print("1. Fetch and store crypto data")
    print("2. Search latest price for a coin")
    choice=input("Enter choice (1/2): ").strip()
    if choice=='1':
        print("Fetching live crypto data....")
        data=fetch_crypto_data()
        if data:
            save_to_db(data)
        else:
            print("No data fetched.")
    elif choice=='2':
        coin_name=input("Enter coin name: ").strip()
        search_coin(coin_name)
    else:
        print("Invalid choice.")
if __name__ == "__main__":
    main()
  




