# Binance Futures Testnet Trading Bot

## Setup
1. Create Binance Futures Testnet account
2. Generate API keys
3. Create `.env` file:
BINANCE_API_KEY=your_key
BINANCE_API_SECRET=your_secret

## Install
pip install -r requirements.txt

## Run
Market Order:
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

Limit Order:
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 70000
