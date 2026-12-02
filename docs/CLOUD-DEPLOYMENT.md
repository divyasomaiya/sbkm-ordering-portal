# Existing v0.2.1 Cloudflare demo? Use UPGRADE-02DEC2026.md, not this fresh-install runbook.

# Deployment runbook — demo only, not executed yet

The planned address is https://bkmasala.clickworthybydtc.com. Nothing has been published or changed on GitHub or Cloudflare. Local testing uses SQLite; Cloudflare uses D1 and R2. The source is shared; data is independent. Do not upload `.local`, backups, credentials or private records.

## Prerequisites
- Client approval to expose demo assets, names, and contact details. Use synthetic buyer data.
- Private GitHub repository `sbkm-ordering-portal` under your account; enable 2FA; `.gitignore` excludes secrets/data. Keep an independent source ZIP.
- Cloudflare account owning the domain; D1 and R2 resources dedicated to SBKM demo. R2 may require billing activation even within free allowances. No service purchase is required for the local preview.
- Node LTS, npm, access to npm registry. Install project dependencies (`npm install`); review `npm audit`, commit generated package-lock.json, run `npm test` and `npm run build`. Inspect the modern build before publishing.

## Set up isolated demo resources

These are example Wrangler CLI commands for the included Wrangler config template (run after npm install). Verify current Cloudflare syntax and pricing in the dashboard. Do not reuse existing DTC database IDs or buckets.

```cmd
npx wrangler login
npx wrangler d1 create sbkm-demo
npx wrangler r2 bucket create sbkm-demo
copy wrangler.example.jsonc wrangler.jsonc
```

Open `wrangler.jsonc`, enter the returned database ID, confirm the R2 bucket name, and confirm account selection. Replace the compatibility date if unsupported by the installed runtime. Never commit environment-specific credentials. Use a secure password manager to generate a unique high-entropy APP_SECRET (64+ random hex characters) and an independent one-time BOOTSTRAP_SECRET. Set them with commands after the Worker exists, using the Cloudflare secret editor or CLI. Do not paste secrets into chat or commit them.

```cmd
npx wrangler d1 execute sbkm-demo --remote --file=db/001-schema.sql
npx wrangler d1 execute sbkm-demo --remote --file=db/002-demo-catalogue.sql
npx wrangler d1 execute sbkm-demo --remote --file=db/003-upgrade.sql
npx wrangler d1 execute sbkm-demo --remote --file=db/004-december-update.sql
npm run build
npx wrangler deploy
npx wrangler secret put APP_SECRET
npx wrangler secret put BOOTSTRAP_SECRET
```

Use the Workers dashboard to inspect the D1 binding and verify that the catalogue API returns 199 parent listings. Configure a staff owner by sending a JSON POST to `/api/staff/bootstrap` with `secret`, `login`, `password` (14+ characters). Use a trusted private local API client or the included interactive script `node scripts/bootstrap-cloud.mjs https://YOUR-WORKER-ADDRESS`. Bootstrap only succeeds when no staff account exists. New owners must change the temporary password in /sbkm on first login. Existing v0.2 cloud databases need only the additive 003 migration after a verified export; do not reseed. Remove BOOTSTRAP_SECRET from the Worker immediately afterward. Do not put credentials in command history. Enable Cloudflare Access or equivalent MFA protection for the staff route and appropriate API routes before publicly exposing the demo; ensure legitimate customer tracking still works.

## Email and WhatsApp
- Owner email: verify the destination in the account, configure the supported Cloudflare send_email binding named OWNER_MAIL, authorized MAIL_FROM, verified destination and enable owner email in staff settings. Beta features and availability can vary; use a test inbox first.
- Customer email: create Resend account, verify sending domain and configure SPF/DKIM; add RESEND_API_KEY as Worker secret, MAIL_FROM as a verified sender; use PUBLIC_ORIGIN for the public tracking link. Enable only after tests. Current adapter sends order acknowledgement only. Existing owner Yahoo mailbox is a destination, not a Gmail requirement. Free tiers and quotas apply.
- WhatsApp: use the new authorized business number in Settings as country code + digits, no '+'. Website-only / optional / focused modes are distinct. Focused mode saves before redirect; customer presses Send manually. No Meta API billing is configured. Coexistence onboarding and approval are not guaranteed and are not required for the demo.
- Analytics: enter GA4 and Clarity IDs, enable the analytics setting, and accept optional analytics on the public website. Only HTTPS public browsing routes load scripts; do not enable before the privacy notice, provider consent settings and masking are configured. Verify real data in the two dashboards.

## Custom domain
Deploy to a workers.dev test address first. In Cloudflare Workers > SBKM demo > Settings > Domains & Routes, add custom domain `bkmasala.clickworthybydtc.com` after verifying it is unused. Do not modify the apex domain, unrelated DNS or email routes. Verify TLS, protected staff routes, API, and media. Do not publish the old React 16 local preview.

## Important blockers before a real launch
- Browser QA, responsive/device testing, accessibility and Lighthouse measurements, real Workers/D1/R2 runtime tests, Cloudflare free CPU and query limits, traffic/load tests, dependency security audit, staff MFA, proper rate limiting/Turnstile, notification retries and privacy policy. Do not weaken password hashing to fit free CPU. Upgrade if needed. Confirm all products, pack options, category assignments, FSSAI/GST details, image permissions and the final domain. Current system models weights; other units, verified account recovery, account ownership verification by SMS/email and contract pricing are pending. Guest PIN enrolment proves control of a particular receipt, not the phone number. Never automatically attach unrelated phone-only history. New accounts use versioned native scrypt; legacy PBKDF2 hashes remain supported where runtime permits. Verify login and CPU limits in the live Worker. If the free plan cannot run the KDF, upgrade or use a verified managed auth solution; do not weaken security. The downloadable colour PDF uses standard Latin fonts; use browser Print order for Unicode/Indian-language output and verify before production. No tax invoice, accounting software integration or online payments are provided. Do not use live customer data until these checks are done.

## Future client handover
Create a BK Masala-owned GitHub organization, Cloudflare account, domain, D1, R2, mail and analytics accounts. Invite developers with least privilege; transfer source or repository, redeploy same build, export/import verified data, copy media and rotate secrets. Do not transfer demo users/orders. Make backups first and verify restoration. Resource configuration is repeated but business code is reusable.
