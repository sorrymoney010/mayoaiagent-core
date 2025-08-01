import os
import time
import psutil

def check_miner_alive(process_name="xmrig"):
    for proc in psutil.process_iter(['pid', 'name']):
        if process_name in proc.info['name']:
            return True
    return False

def restart_miner():
    print("Miner not found. Restarting...")
    os.system("python3 cloud_miner_launcher.py")

if __name__ == "__main__":
    while True:
        if not check_miner_alive():
            restart_miner()
        time.sleep(60)
