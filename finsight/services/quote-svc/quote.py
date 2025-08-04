import os
import asyncio
import json
import datetime as dt
import yfinance as yf
import asyncpg
import redis.asyncio as redis

TICKERS   = os.getenv("TICKERS", "AAPL,MSFT,SPY").split(",")
INTERVAL  = int(os.getenv("INTERVAL", "5"))          # secondes
REDIS_URL = os.getenv("REDIS_URL", "redis://redis:6379")
POSTGRES_DSN = os.getenv("POSTGRES_DSN", "postgresql://finsight:finsight@postgres:5432/finsight")


async def main():
    rcli = redis.from_url(REDIS_URL, decode_responses=True)
    pg   = await asyncpg.create_pool(dsn=POSTGRES_DSN)
    while True:
        now = dt.datetime.utcnow()
        for t in TICKERS:
            price = yf.Ticker(t).fast_info["lastPrice"]
            data = {"ticker": t, "price": price, "ts": now.isoformat()}
            await rcli.publish(f"quote:{t}", json.dumps(data))
            await pg.execute(
                "INSERT INTO quotes(ticker, price, ts) VALUES($1,$2,$3)",
                t, price, now
            )
        await asyncio.sleep(INTERVAL)


if __name__ == "__main__":
    asyncio.run(main())
