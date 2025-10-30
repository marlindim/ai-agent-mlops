CREATE TABLE IF NOT EXISTS accepted (
  id SERIAL PRIMARY KEY,
  text TEXT NOT NULL,
  confidence FLOAT,
  created_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE IF NOT EXISTS moderation_queue (
  id SERIAL PRIMARY KEY,
  text TEXT NOT NULL,
  confidence FLOAT,
  created_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE IF NOT EXISTS flagged (
  id SERIAL PRIMARY KEY,
  text TEXT NOT NULL,
  confidence FLOAT,
  created_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE IF NOT EXISTS audit_log (
  id SERIAL PRIMARY KEY,
  text TEXT NOT NULL,
  category TEXT,
  confidence FLOAT,
  action TEXT,
  model_version TEXT,
  created_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE IF NOT EXISTS counters (
  name TEXT PRIMARY KEY,
  count BIGINT DEFAULT 0
);

INSERT INTO counters (name, count) VALUES ('flagged', 0) ON CONFLICT (name) DO NOTHING;
