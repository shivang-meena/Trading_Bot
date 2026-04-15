# Binance Testnet Trading Bot 🚀

A simple, secure, and structured Python-based trading bot that places Market and Limit orders on the Binance Testnet.

## Project Structure

```text
TRADING_BOT/
├── bot/
│   ├── __init__.py         # Marks bot as a package
│   ├── client.py           # Handles Binance API connections & signatures
│   ├── logging_config.py   # Setup for logging output
│   ├── orders.py           # Order execution logic
│   └── validators.py       # Input validation logic
├── .env                    # Environment variables (API Keys) - NOT uploaded to Git
├── .gitignore              # Ignores sensitive files and logs
├── cli.py                  # Command-line interface entry point
├── README.md               # Project documentation
└── requirements.txt        # Python dependencies