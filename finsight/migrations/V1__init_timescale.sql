CREATE EXTENSION IF NOT EXISTS timescaledb CASCADE;
CREATE TABLE quotes(
  ticker TEXT NOT NULL,
  price  DOUBLE PRECISION,
  ts     TIMESTAMP WITH TIME ZONE NOT NULL,
  PRIMARY KEY (ticker, ts)
);
SELECT create_hypertable('quotes', 'ts', if_not_exists => TRUE);

CREATE TABLE news(
  id SERIAL PRIMARY KEY,
  ticker TEXT NOT NULL,
  title TEXT,
  link TEXT,
  published_at TIMESTAMPTZ
);

CREATE TABLE risk_free(
  id SERIAL PRIMARY KEY,
  rate DOUBLE PRECISION,
  as_of TIMESTAMPTZ
);