import os
import subprocess

def launch_xmrig(config_path="config/xmrig_config.json"):
    print("Launching XMRig miner...")
    return subprocess.Popen(["xmrig", "-c", config_path])

if __name__ == "__main__":
    launch_xmrig()
