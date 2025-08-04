import os
import asyncio
import datetime as dt
import feedparser
import asyncpg
import json
import redis.asyncio as redis   # client asynchrone officiel

FEED_URLS = {
    "AAPL": "https://www.investing.com/rss/feeds/301.rss",
    "MSFT": "https://www.investing.com/rss/feeds/302.rss",
}

REDIS_URL   = os.getenv("REDIS_URL",   "redis://redis:6379")
POSTGRES_DSN = os.getenv("POSTGRES_DSN", "postgresql://finsight:finsight@postgres:5432/finsight")


async def fetch_feed(ticker: str, url: str, pg, rcli):
    """Récupère 10 entrées RSS et les stocke + publie sur Redis."""
    feed = feedparser.parse(url)
    for e in feed.entries[:10]:
        ts = dt.datetime(*e.published_parsed[:6])
        await pg.execute(
            """INSERT INTO news(ticker, title, link, published_at)
               VALUES($1,$2,$3,$4) ON CONFLICT DO NOTHING""",
            ticker, e.title, e.link, ts
        )
        await rcli.publish(
            "news",
            json.dumps({"ticker": ticker, "title": e.title, "link": e.link, "ts": ts.isoformat()})
        )


async def main():
    pg   = await asyncpg.create_pool(dsn=POSTGRES_DSN)
    rcli = redis.from_url(REDIS_URL, decode_responses=True)
    while True:
        tasks = [fetch_feed(t, u, pg, rcli) for t, u in FEED_URLS.items()]
        await asyncio.gather(*tasks)
        await asyncio.sleep(600)      # 10 min


if __name__ == "__main__":
    asyncio.run(main())
