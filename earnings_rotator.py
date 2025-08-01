import json
import time

def rotate_wallets(config_file="config/wallet_config.json"):
    with open(config_file, "r") as f:
        wallets = json.load(f)

    for coin, wallet_list in wallets.items():
        print(f"[{coin}] Active wallet: {wallet_list[0]}")
        wallet_list.append(wallet_list.pop(0))
        print(f"[{coin}] Rotated wallet: {wallet_list[0]}")

    with open(config_file, "w") as f:
        json.dump(wallets, f, indent=2)

if __name__ == "__main__":
    rotate_wallets()
