-- Swarm Game Script Library | Cloudflare D1 (SQLite) schema
-- Import: npx wrangler d1 execute swarm-script-library --remote --file=schema/d1-schema.sql
-- Then:   npx wrangler d1 execute swarm-script-library --remote --file=schema/d1-seed.sql
-- Safe to re-run: drops and recreates every object.

PRAGMA foreign_keys = ON;

DROP TRIGGER IF EXISTS scripts_fts_ai;
DROP TRIGGER IF EXISTS scripts_fts_ad;
DROP TRIGGER IF EXISTS scripts_fts_au;
DROP TABLE IF EXISTS scripts_fts;
DROP TABLE IF EXISTS script_tags;
DROP TABLE IF EXISTS scripts;
DROP TABLE IF EXISTS engines;
DROP TABLE IF EXISTS genres;
DROP TABLE IF EXISTS core_systems;
DROP TABLE IF EXISTS library_meta;

-- Library level metadata (name, version, generated time, counts).
CREATE TABLE library_meta (
  key   TEXT PRIMARY KEY,
  value TEXT NOT NULL
);

-- The 12 core game genres.
CREATE TABLE genres (
  id          TEXT PRIMARY KEY,          -- folder slug, e.g. 01-platformer-2d
  name        TEXT NOT NULL,
  description TEXT NOT NULL DEFAULT '',
  sort_order  INTEGER NOT NULL DEFAULT 0
);

-- Shared systems that plug into any genre.
CREATE TABLE core_systems (
  id          TEXT PRIMARY KEY,          -- folder slug, e.g. save-load
  name        TEXT NOT NULL,
  description TEXT NOT NULL DEFAULT ''
);

CREATE TABLE engines (
  id             TEXT PRIMARY KEY,       -- godot, unity, html5, pygame
  name           TEXT NOT NULL,
  language       TEXT NOT NULL,
  file_extension TEXT NOT NULL
);

-- One row per baseline script pack (one manifest.json).
CREATE TABLE scripts (
  id              TEXT PRIMARY KEY,      -- manifest id
  title           TEXT NOT NULL,
  summary         TEXT NOT NULL DEFAULT '',
  category        TEXT NOT NULL CHECK (category IN ('genre', 'core')),
  category_slug   TEXT NOT NULL,         -- genre id or core system id
  genre_id        TEXT REFERENCES genres(id),
  core_system_id  TEXT REFERENCES core_systems(id),
  engine_id       TEXT NOT NULL REFERENCES engines(id),
  engine_version  TEXT NOT NULL DEFAULT '',
  language        TEXT NOT NULL,
  version         TEXT NOT NULL DEFAULT '1.0.0',
  license         TEXT NOT NULL DEFAULT 'MIT',
  status          TEXT NOT NULL DEFAULT 'baseline',
  path            TEXT NOT NULL,         -- folder path inside the repo
  entry_path      TEXT NOT NULL,         -- repo path of the entry file
  files_json      TEXT NOT NULL DEFAULT '[]',
  dependencies    TEXT NOT NULL DEFAULT '[]',
  core_systems    TEXT NOT NULL DEFAULT '[]',
  tags_text       TEXT NOT NULL DEFAULT '',
  setup           TEXT NOT NULL DEFAULT '',
  sha256          TEXT NOT NULL DEFAULT '',
  size_bytes      INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE script_tags (
  script_id TEXT NOT NULL REFERENCES scripts(id) ON DELETE CASCADE,
  tag       TEXT NOT NULL,
  PRIMARY KEY (script_id, tag)
);

CREATE INDEX idx_scripts_genre    ON scripts(genre_id);
CREATE INDEX idx_scripts_core     ON scripts(core_system_id);
CREATE INDEX idx_scripts_engine   ON scripts(engine_id);
CREATE INDEX idx_scripts_category ON scripts(category, category_slug);
CREATE INDEX idx_scripts_language ON scripts(language);
CREATE INDEX idx_script_tags_tag  ON script_tags(tag);

-- Full text search over title, summary, tags, category and engine.
CREATE VIRTUAL TABLE scripts_fts USING fts5(
  script_id UNINDEXED,
  title,
  summary,
  tags,
  category_slug,
  engine_id,
  tokenize = 'porter unicode61'
);

CREATE TRIGGER scripts_fts_ai AFTER INSERT ON scripts BEGIN
  INSERT INTO scripts_fts(rowid, script_id, title, summary, tags, category_slug, engine_id)
  VALUES (new.rowid, new.id, new.title, new.summary, new.tags_text, new.category_slug, new.engine_id);
END;

CREATE TRIGGER scripts_fts_ad AFTER DELETE ON scripts BEGIN
  DELETE FROM scripts_fts WHERE rowid = old.rowid;
END;

CREATE TRIGGER scripts_fts_au AFTER UPDATE ON scripts BEGIN
  DELETE FROM scripts_fts WHERE rowid = old.rowid;
  INSERT INTO scripts_fts(rowid, script_id, title, summary, tags, category_slug, engine_id)
  VALUES (new.rowid, new.id, new.title, new.summary, new.tags_text, new.category_slug, new.engine_id);
END;
