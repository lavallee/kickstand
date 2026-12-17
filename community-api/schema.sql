-- Kickstand Community Layer (Cloudflare D1 / SQLite)

CREATE TABLE IF NOT EXISTS users (
  id TEXT PRIMARY KEY,
  handle TEXT UNIQUE NOT NULL,
  display_name TEXT NOT NULL,
  email TEXT UNIQUE,
  github_id TEXT UNIQUE,
  avatar_url TEXT,
  affiliation TEXT,
  profile_url TEXT,
  role TEXT NOT NULL DEFAULT 'contributor', -- contributor | steward | admin
  karma_total INTEGER NOT NULL DEFAULT 0,
  created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS dataset_votes (
  dataset_slug TEXT NOT NULL,
  user_id TEXT NOT NULL REFERENCES users(id),
  created_at TEXT NOT NULL,
  PRIMARY KEY (dataset_slug, user_id)
);

CREATE TABLE IF NOT EXISTS dataset_claims (
  dataset_slug TEXT PRIMARY KEY,
  user_id TEXT NOT NULL REFERENCES users(id),
  note TEXT,
  claimed_at TEXT NOT NULL,
  expires_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS submissions (
  id TEXT PRIMARY KEY,
  user_id TEXT NOT NULL REFERENCES users(id),
  dataset_slug TEXT NOT NULL,
  kind TEXT NOT NULL, -- caveat | harvest_batch | eval_case | garden_fix
  payload_json TEXT NOT NULL,
  auto_checks_json TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'pending', -- pending | approved | changes_requested | rejected
  reviewer_id TEXT REFERENCES users(id),
  github_pr_url TEXT,
  created_at TEXT NOT NULL,
  reviewed_at TEXT
);

CREATE TABLE IF NOT EXISTS karma_events (
  id TEXT PRIMARY KEY,
  user_id TEXT NOT NULL REFERENCES users(id),
  submission_id TEXT REFERENCES submissions(id),
  dataset_slug TEXT,
  reason TEXT NOT NULL,
  points INTEGER NOT NULL,
  created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS stewards (
  dataset_slug TEXT NOT NULL,
  user_id TEXT NOT NULL REFERENCES users(id),
  adopted_at TEXT NOT NULL,
  last_checked_at TEXT,
  PRIMARY KEY (dataset_slug, user_id)
);

CREATE INDEX IF NOT EXISTS idx_submissions_status ON submissions(status, created_at);
CREATE INDEX IF NOT EXISTS idx_karma_user ON karma_events(user_id, created_at);
CREATE INDEX IF NOT EXISTS idx_claims_expires ON dataset_claims(expires_at);
