-- Migration V2 : table pour le taux sans risque
CREATE TABLE IF NOT EXISTS risk_free (
  id    SERIAL PRIMARY KEY,
  rate  DOUBLE PRECISION,
  as_of TIMESTAMPTZ
);
