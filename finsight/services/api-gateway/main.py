import os, json, asyncio, redis.asyncio as redis, asyncpg
from fastapi import FastAPI, WebSocket, WebSocketDisconnect, Query
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"])

REDIS_URL = os.getenv("REDIS_URL", "redis://redis:6379")
POSTGRES_DSN = os.getenv("POSTGRES_DSN", "postgresql://finsight:finsight@postgres:5432/finsight")

@app.on_event("startup")
async def startup():
    app.state.redis = redis.from_url(REDIS_URL, decode_responses=True)
    app.state.pg = await asyncpg.create_pool(dsn=POSTGRES_DSN)

@app.get("/news")
async def news(ticker: str = Query("AAPL"), limit: int = 20):
    rows = await app.state.pg.fetch("""SELECT title, link, published_at
                                        FROM news
                                        WHERE ticker = $1
                                        ORDER BY published_at DESC
                                        LIMIT $2""", ticker, limit)
    return [{"title": r[0], "link": r[1], "time": r[2].isoformat()} for r in rows]

@app.get("/riskfree")
async def rf():
    row = await app.state.pg.fetchrow("SELECT rate FROM risk_free ORDER BY as_of DESC LIMIT 1")
    return {"rate": row[0] if row else None}

@app.websocket("/ws/quotes/{ticker}")
async def ws_quotes(ws: WebSocket, ticker: str):
    await ws.accept()
    redis = app.state.redis
    pubsub = redis.pubsub()
    channel = f"quote:{ticker.upper()}"
    await pubsub.subscribe(channel)
    try:
        async for msg in pubsub.listen():
            if msg["type"] == "message":
                await ws.send_text(msg["data"])
    except WebSocketDisconnect:
        await pubsub.unsubscribe(channel)
