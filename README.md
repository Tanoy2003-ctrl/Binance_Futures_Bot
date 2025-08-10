# Binance Futures Trading Bot – CLI + Binance Testnet API

This project provides a **command-line interface (CLI)** to place trades on the **Binance USDT-M Futures Testnet**. It allows safe testing of trading strategies without using real funds by connecting to Binance’s official futures sandbox environment.

------------------------------------------------------------
📌 Features
------------------------------------------------------------
- Command-line interface for quick order placement
- Supports:
  - **BUY (Long)** and **SELL (Short)** positions
  - **Market** orders
  - **Limit** orders
- Connects to Binance **USDT-M Futures Testnet** (no real money, risk-free)
- Reads API keys securely from `.env` file
- Error handling for invalid inputs and API restrictions

------------------------------------------------------------
📂 Project Structure
------------------------------------------------------------
project/
├── binance_client.py   # Testnet API connection logic
├── futures_bot.py      # Main CLI trading script
├── requirements.txt    # All dependencies
└── README.md           # This file

------------------------------------------------------------
🛠 Requirements
------------------------------------------------------------
- Python **3.8+**
- Binance Futures Testnet account → https://testnet.binancefuture.com/
- Testnet API Key & Secret Key
- Internet connection

------------------------------------------------------------
📥 Installation
------------------------------------------------------------
1. Clone the repository or download the files:
   git clone https://github.com/yourusername/binance-futures-bot.git
   cd binance-futures-bot

2. Create and activate a virtual environment (recommended):
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS/Linux
   source venv/bin/activate

3. Install dependencies:
   pip install -r requirements.txt

4. Create a `.env` file in the project root with:
   BINANCE_API_KEY=your_testnet_api_key
   BINANCE_API_SECRET=your_testnet_secret_key

------------------------------------------------------------
▶️ Usage
------------------------------------------------------------
Run the bot from your terminal with required arguments:
   python futures_bot.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

Arguments:
- --symbol → Trading pair (e.g., BTCUSDT)
- --side → BUY or SELL
- --type → MARKET or LIMIT
- --quantity → Amount to trade

Example:
   python futures_bot.py --symbol ETHUSDT --side SELL --type MARKET --quantity 0.01
