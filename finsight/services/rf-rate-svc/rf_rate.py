import os, asyncio, datetime as dt, asyncpg, requests

FRED_KEY = os.getenv("FRED_API_KEY")
REDIS_URL = os.getenv("REDIS_URL", "redis://redis:6379")
POSTGRES_DSN = os.getenv("POSTGRES_DSN", "postgresql://finsight:finsight@postgres:5432/finsight")

async def main():
    pg = await asyncpg.create_pool(dsn=POSTGRES_DSN)
    while True:
        r = requests.get("https://api.stlouisfed.org/fred/series/observations", params={
            "series_id": "DGS1", "api_key": FRED_KEY, "file_type": "json", "limit": 1})
        obs = float(r.json()["observations"][0]["value"])
        as_of = dt.datetime.utcnow()
        await pg.execute("INSERT INTO risk_free(rate, as_of) VALUES($1,$2)", obs, as_of)
        await asyncio.sleep(86400)  # once / day

if __name__ == "__main__":
    asyncio.run(main())
