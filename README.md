# SBKM version 02December 2026
**Technical version 0.2.2 — working local development demo, not a production release**

Shah Bhavanji Kunvarji & Co. / B.K. Masala & Dry Fruits, Crawford Market, Mumbai.
A price-on-request catalogue and order-request portal, with a real database-backed staff workspace. Existing accounting software remains separate. Nothing in this demo is a tax invoice.

## Existing live deployment? Read this first

**[Upgrade guide — 02 December](docs/UPGRADE-02DEC2026.md)** is authoritative for upgrading your existing Cloudflare demo. Apply only `db/004-december-update.sql` after a verified export. Do not reseed. [Image upload](docs/IMAGE-UPLOAD.md), [developer brief](docs/DEVELOPER-BRIEF-02DEC.md), [policy review](docs/POLICY-REVIEW.md), [test results](docs/TEST-RESULTS.md). The sections below describe the original local preview; the December upgrade guide supersedes older instructions.

## START HERE (Windows, no npm install required)

1. Extract the entire ZIP to a new folder (do not run it from inside the ZIP). Do not overwrite ShopVista.
2. Node.js 22.13 or later is required. Your existing Node 26 installation should work; actual validation was on Node 22.16/Linux. `node -v` checks your version.
3. Double-click **START-SBKM.cmd**. Keep the command window open. It automatically creates a local SQLite database, loads the demo catalogue, and generates a unique owner password on first launch. It does not connect to MongoDB or your existing business database. No admin default password is shipped.
4. Double-click **OPEN-STORE.cmd** (or open http://localhost:8787 in Chrome).
5. Double-click **OPEN-STAFF.cmd** (http://localhost:8787/sbkm). Staff ID is `owner`; read the generated password in the startup terminal or `.local/LOCAL-LOGIN.txt`. Keep the password private. A new installation requires you to change the temporary password before accessing staff operations. Existing v0.2 users keep their current password; change it in the Password tab.
6. Use fictional buyer data only. Do not enable real emails, enter actual customer data, publish the local preview, or use it for real commercial orders. The demo listens on your PC only (127.0.0.1).
7. Press Ctrl+C in the server terminal to stop it. Restart using START-SBKM.cmd; orders remain in `.local/sbkm.sqlite`. If port 8787 is in use, stop the other application or set a different PORT in CMD before `node server/local.mjs`.

## Upgrading from v0.2 (preserve orders and images)

Read `docs/UPGRADE-AND-STAFF-GUIDE.md` first. Stop both servers, back up the old folder and copy its `.local` folder into this new SBKM folder before the first run. Do not upload `.local` to GitHub or Cloudflare. The additive migration preserves earlier records and creates new sequential IDs.

## Show the client

- Search `kaju` or `badam`, or try Hindi / Gujarati aliases.
- Select Cashew Nuts / Kaju, W320, 250 g, add to bag. Select W240, 1 kg, add separately. Edit and change quantities in the bag.
- Checkout: choose Business / B2B, enter a fictional name, valid-format mobile number and Company. The order is saved before confirmation.
- Download the purchase request PDF. Open the staff portal in another browser window. Find the order under Orders. Propose zero quantity for an unavailable line or a substitute SKU, add a reason, then submit the revision.
- Return to My orders, use the saved reference and tracking code, view and accept/reject the revision. Original lines remain visible. There is no insecure phone-only order lookup.
- Staff Settings has hidden/public price visibility, three ordering modes, optional WhatsApp number and email configuration. All external communications are disabled/unconfigured initially. Enter only an authorized test number before demonstrating the WhatsApp links. WhatsApp always requires Send; it does not create another order.

## Included

- 220 source rows (114 Excel, 106 PDF), 203 draft master records after candidate reconciliation, 199 parent listings after grouping core cashew and almond grades, 707 demo pack/grade variants. 12 categories; individual branded masala listings pending. Pack options not in the source are provisional and explicitly marked. Rates have NOT been imported from the conflicting source lists.
- PDF-catalogue logo crop and original vector category illustrations; no real product photography claimed. Upload the 60 authorized photographs manually through Catalogue > Edit > Product photos; the direct Drive image bytes were not transferred into this archive. Compression takes place in the browser, with upload limits and image signatures checked server-side.
- Local SQLite persistence, same API source intended for Cloudflare D1; local image storage adapter intended to be replaced by R2 in the Cloudflare environment.
- Staff owner/orders/catalogue/viewer roles, PBKDF2 password hashes, hashed session tokens, cookie authentication, basic IP rate limiting, optimistic revision edits, immutable original request, price hiding on server, manual product and variant editor, CSV price preview/import (15 rows per batch), order PDF, JSON business-data export, encrypted local backup & separate restore.
- Configurable WhatsApp sharing (manual), notification settings, Cloudflare owner email and Resend acknowledgement integration scaffolding. Email integrations require real provider configuration and delivery testing. Analytics optionally load on HTTPS public browsing routes after visitor consent; verify both providers before launch. Added four-image galleries, catalogue CSV round trip, mobile/PIN accounts, sequential IDs, colour PDF and archive/delete/restore. Full notification templates, API WhatsApp, verified account recovery, contract pricing, price history, true XLSX import, quantity units beyond weight packs, and scheduled cloud backups are future work.

## Local vs cloud

`public/` contains a self-contained local React 16 preview (vendored runtime, legacy, not for publishing). The source in `src/` is also wired for a modern React 19/Vite production build in `index.html`. npm access was unavailable during package generation, so modern npm install/build and Cloudflare deploy could not be tested. Do not upload `public/` as the production site. Use `npm install`, `npm run build`, test `dist/` through Wrangler and complete the checks in docs/CLOUD-DEPLOYMENT.md. For local source edits, copy src/app.mjs and src/style.css to public/ using `node scripts/sync-preview.mjs`.

## Validation status

18 real HTTP integration tests passed, ; the encrypted backup/restore utility is retained from v0.2. The browser test environment blocked localhost navigation by administrator policy, so visual and interactive browser QA must be completed on your PC. Cloudflare deployment, full browser compatibility, free-tier CPU budget, provider email delivery and 100/500 orders/day load testing are NOT verified. Production requires separate security, privacy, data validation, performance and dependency audits. Do not claim production readiness to the client.

To run the backend tests: `npm test` (no package install needed, tests use temporary isolated database). See `docs/TEST-RESULTS.md`.
## Cloud Deployment

- Release: SBKM v0.2.2 - 02 December 2026
- Hosting: Cloudflare Workers
- Source control: GitHub
- Deployment workflow: Cloudflare Workers Builds
- Database: Cloudflare D1
- Media storage: Cloudflare R2
