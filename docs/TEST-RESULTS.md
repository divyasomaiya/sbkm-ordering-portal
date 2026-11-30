# v0.2.1 verification
- Node v22.16.0, Linux. 18/18 real HTTP integration tests pass against fresh temporary SQLite databases.
- Includes sequential refs, idempotent orders, customer PIN/receipt claiming, account session, staff password rotation, role restrictions, order archive/delete/restore, four-photo cap, cover/remove, product visibility, price confidentiality, CSV preview/apply, settings and static routes.
- Generated sample colour A4 PDF from a real local order, rendered with Poppler and visually inspected. PDF uses standard Latin fonts; HTML browser print available for Unicode.
- `node --check` on both UI and backend sources.
- Chromium localhost navigation blocked by environment policy (ERR_BLOCKED_BY_ADMINISTRATOR). No claim of interactive visual or mobile QA.
- npm registry DNS unavailable (EAI_AGAIN); modern React/Vite build, Wrangler, live D1/R2, authentication CPU budget, email, analytics, voice recognition, and WhatsApp redirect against real devices not end-to-end verified. Source included; run private deployment smoke test before sharing or taking real orders.
