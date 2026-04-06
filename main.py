import os
from dotenv import load_dotenv
from alpaca.data.live import StockDataStream
from alpaca.data.live import CryptoDataStream
from alpaca.data.enums import DataFeed

load_dotenv()

API_KEY = os.getenv("ALPACA_API_KEY")
SECRET_KEY = os.getenv("ALPACA_SECRET_KEY")

# Free tier uses "iex" feed. Paid subscription unlocks "sip" (full tape)
stream = StockDataStream(API_KEY, SECRET_KEY, feed=DataFeed.IEX)

async def on_trade(data):
    print(f"[TRADE] {data.symbol} | Price: {data.price} | Size: {data.size} | Time: {data.timestamp}")

async def on_quote(data):
    print(f"[QUOTE] {data.symbol} | Bid: {data.bid_price} | Ask: {data.ask_price}")

# Subscribe to whatever tickers you want
stream.subscribe_trades(on_trade,  "AAPL", "TSLA", "NVDA", "SPY", "AMD")
stream.subscribe_quotes(on_quote,  "AAPL", "TSLA", "NVDA", "SPY", "AMD")

stream.run()


###CRYPTO
#stream = CryptoDataStream(API_KEY, SECRET_KEY)

#async def on_trade(data):
#    print(f"[TRADE] {data.symbol} | Price: {data.price} | Size: {data.size} | Time: {data.timestamp}")

#stream.subscribe_trades(on_trade, "BTC/USD", "ETH/USD")

#stream.run()