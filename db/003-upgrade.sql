-- Additive migration. Safe to run on a v0.2 database and on fresh installs.
CREATE TABLE IF NOT EXISTS order_numbers(year INTEGER NOT NULL,serial INTEGER NOT NULL,request_key TEXT NOT NULL UNIQUE,PRIMARY KEY(year,serial));
CREATE TABLE IF NOT EXISTS order_flags(order_id TEXT PRIMARY KEY REFERENCES orders(id),state TEXT NOT NULL CHECK(state IN('archived','deleted')),updated_at TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS product_flags(product_id TEXT PRIMARY KEY REFERENCES products(id),state TEXT NOT NULL CHECK(state IN('archived','deleted')),updated_at TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS product_photos(product_id TEXT NOT NULL REFERENCES products(id),image_key TEXT NOT NULL,position INTEGER NOT NULL CHECK(position BETWEEN 0 AND 3),PRIMARY KEY(product_id,position),UNIQUE(product_id,image_key));
INSERT OR IGNORE INTO product_photos(product_id,image_key,position) SELECT id,image_key,0 FROM products WHERE image_key<>'';
CREATE TABLE IF NOT EXISTS buyer_accounts(id TEXT PRIMARY KEY,phone TEXT NOT NULL UNIQUE,pin_hash TEXT NOT NULL,salt TEXT NOT NULL,created_at TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS buyer_sessions(token_hash TEXT PRIMARY KEY,buyer_id TEXT NOT NULL REFERENCES buyer_accounts(id),expires INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS buyer_orders(order_id TEXT PRIMARY KEY REFERENCES orders(id),buyer_id TEXT NOT NULL REFERENCES buyer_accounts(id));
CREATE TABLE IF NOT EXISTS staff_password_reset(staff_id TEXT PRIMARY KEY REFERENCES staff(id));
INSERT OR IGNORE INTO settings VALUES('analytics_enabled','false'),('map_url',''),('google_profile_url','https://share.google/4gDRXyQgixRtmhkJ9'),('facebook_url','https://www.facebook.com/BhavanjiKunvarji');
