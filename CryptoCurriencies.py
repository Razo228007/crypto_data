"""
------------------------------------------------------------
 Script Name:        CryptoCurrencies.py
 Description:        This script retrieves and displays real-time
                     cryptocurrency statistics, including price,
                     market capitalization, and 24-hour change.

 Author:             Razo Bazeyan
 Created On:         05.12.2025
 Last Modified:      08.12.2025

 Version:            1.1
 Python Version:     3.x

 Usage:
     python CryptoCurrencies.py

 Dependencies:
     - requests

 Notes:
     - Uses the CoinGecko API for cryptocurrency data.
------------------------------------------------------------
"""

import requests
from datetime import datetime

def get_time():
    return datetime.now().strftime('%Y-%m-%d %H:%M:%S')

def get_crypto_data(coin_ids, vs_currency="usd"):
    coins = ",".join(coin_ids)
    url = "https://api.coingecko.com/api/v3/simple/price"
    
    params = {
        "ids": coins,
        "vs_currencies": vs_currency,
        "include_market_cap": "true",
        "include_24hr_vol": "true",
        "include_24hr_change": "true"
    }
    
    response = requests.get(url, params=params)
    if response.status_code != 200:
        print("Error fetching data!")
        return None
    
    return response.json()

def display_crypto_data(coin_ids):
    data = get_crypto_data(coin_ids)
    if data:
        print(f"Timestamp: {get_time()}")
        for coin in coin_ids:
            info = data.get(coin, {})
            print(f"{coin.capitalize()}: Price=${info.get('usd')} | Market Cap=${info.get('usd_market_cap')} | 24h Change={info.get('usd_24h_change')}")
    else:
        print("No data available!")

if __name__ == "__main__":
    coins_list = ["bitcoin", "ethereum", "xrp"]
    display_crypto_data(coins_list)
