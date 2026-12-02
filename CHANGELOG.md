# v0.2.2 — 02 December 2026
- Mobile navigation at top; accessible CSS ticker; centered copyright and expanded footer.
- 13 customer information pages; business identity fields, private addresses and privacy request workflow.
- Automatic customer profile and first-order account/session; explicit signup and optional PIN; private cross-device access only.
- Monthly IST sequence, PO filenames; additive 004 migration retains existing records.
- 109 product alias expansions; drag-and-drop up to four photos.
- Versioned scrypt for new hashes, legacy PBKDF2 verification, safe error incident identifiers. Cloud runtime still unverified.
- 23 passing local tests, responsive fixture checks; Windows cleanup improved; deployment guide and read-only smoke check.

# 0.2.1 — SBKM version 30November 2026 (revision)

- Additive database migration, serial order references by IST calendar year; original IDs preserved.
- Four photos per product, cover selection and removal, no editor close on upload.
- Archive, delete (recoverable), hide/restore, order search, quick-look order counts.
- Receipt-linked mobile/PIN accounts; no insecure phone-only history lookup.
- Mandatory temporary-password rotation, subsequent change password and session revocation.
- Colour order PDF, print preview, favicon, public contact links, voice search with browser capability fallback, hover and floating shortcuts.
- Catalogue CSV round trip, price template readable names, IST export filenames, consent-gated analytics.
- 18 HTTP integration tests passed; browser/cloud build and deployment pending.

# Changelog
## 0.2.0 — 30 November 2026
First runnable local demo: storefront, real SQLite persistence, 12 categories, 199 parent listings, 707 provisional/explicit variants, staff portal at /sbkm, order tracking, revision approvals, hidden prices and price editing, CSV price import, image upload, PDF request, staff roles, encrypted backups and deployment template. Cloud integrations not deployed/tested. See README limitations.
## 0.1.0
Catalogue staging and initial schema/cart foundation.
