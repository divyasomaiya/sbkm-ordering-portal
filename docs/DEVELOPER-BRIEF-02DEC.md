# SBKM v0.2.2 / brief for owner & developer

Purpose: a price-hidden digital product catalogue and order-request portal for Shah Bhavanji Kunvarji & Co. Retail and B2B buyers can browse freely, select independent grade/pack variants, submit an order request and optionally share a saved order over WhatsApp. Staff review, revise, confirm, archive and export orders. Existing billing software remains unchanged.

Architecture: React 19 + Vite; Cloudflare Workers API; D1 SQLite-compatible relational database; R2 product media; GitHub private source repo. Local preview uses Node and SQLite with a separate data directory. Cloud demo Worker/D1/R2 names are sbkm-demo; temporary address sbkm-demo.yapxyz19.workers.dev; intended custom demo domain bkmasala.clickworthybydtc.com (not connected by this release).

New: responsive top menu + CSS ticker, footer, 13 informational pages, 3 account pages, business identification fields, automatic customer profile and first-order device session, optional PIN with cross-device auth, monthly IST numbering, safe migration, 109 alias updates, drag-and-drop four-photo gallery, versioned scrypt hashes and error incident references, Windows test cleanup. No anonymous phone-only access to private order history. No destructive migration, no new infrastructure. Existing app features kept.

Tests: 23 local tests, including real HTTP flow, migration preservation and owner bootstrap handler. In-memory browser fixture checked responsive rendering at 320/390/768/1440 px; not a real live network test. Modern production build and live Cloudflare authentication/CPU, mobile Safari, R2, actual supplied photo mapping and real email/analytics/WhatsApp must still be verified. No paid subscription or cloud configuration changed by packaging.
