# Autonomous Wealth Engine

Build and manage AI + Cloud + Crypto miner nodes. This system deploys miners to VPS, rotates wallets, tracks earnings, and displays stats in a Streamlit dashboard.

## Modules

- `cloud_miner_launcher.py`: Launches miner on cloud node
- `node_manager.py`: Restarts miner if stopped
- `dashboard_stats.py`: Resource monitor dashboard
- `earnings_rotator.py`: Rotates wallets for payouts

## Setup

1. Fill in `.env`
2. Run `cloud_miner_launcher.py`
3. Start Streamlit: `streamlit run dashboard_stats.py`

Powered by AI, automated with Python.
