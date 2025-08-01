import requests
import subprocess
import json
import time

from pycoingecko import CoinGeckoAPI

cg = CoinGeckoAPI()

COINS = {
    "monero": {"symbol": "xmr", "miner": "xmrig", "difficulty_api": "https://localmonero.co/blocks/api/get_stats"},
    "veruscoin": {"symbol": "vrsc", "miner": "verusminer", "difficulty_api": None}
}

def get_price(symbol):
    data = cg.get_price(ids=symbol, vs_currencies='usd')
    return data[symbol]['usd'] if symbol in data else 0

def get_monero_difficulty():
    try:
        r = requests.get(COINS["monero"]["difficulty_api"])
        return r.json().get("difficulty", 1)
    except:
        return 1

def choose_best_coin():
    xmr_price = get_price("monero")
    vrsc_price = get_price("verus-coin")
    xmr_diff = get_monero_difficulty()
    # Hypothetical: lower diff * price = better yield
    xmr_score = xmr_price / xmr_diff
    vrsc_score = vrsc_price / 1  # Placeholder difficulty

    return "monero" if xmr_score > vrsc_score else "veruscoin"

def switch_and_mine():
    best = choose_best_coin()
    miner = COINS[best]["miner"]
    print(f"⛏️ Switching to: {best} with miner {miner}")
    subprocess.run(["pkill", "-f", "xmrig"])
    subprocess.run(["pkill", "-f", "verusminer"])
    subprocess.Popen([miner])

if __name__ == "__main__":
    while True:
        switch_and_mine()
        time.sleep(3600)  # Check hourly
