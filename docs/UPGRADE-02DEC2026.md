# SBKM v0.2.2 — 02 December 2026 — update instructions

## What this release is
An upgrade to v0.2.1. It retains the existing React/Cloudflare architecture, 199 draft parent listings, 707 provisional variants and 12 categories. It is not a new site. Existing yearly order references, D1 orders, accounts, settings and R2 photographs are retained. The actual live authentication problem has not been reproduced in this environment; new credentials use versioned scrypt, while legacy hashes retain their original PBKDF2 verification. The free Workers CPU budget must be tested with the new KDF. Do not reduce KDF parameters to fit a free quota; use a suitable plan or reviewed managed authentication if necessary.

## First: choose ONE working copy on Windows
Your existing folder, as previously used, is:
`C:\Users\User\Downloads\SBKM-v0.2.1-30November2026\SBKM`

Keep an untouched copy of that folder in a separate private location. Stop the local preview first. If it contains `.local`, that holds the local SQLite database and media; it is NOT the Cloudflare database. Do not upload it to GitHub.

Recommended: use GitHub Desktop to clone `divyasomaiya/sbkm-ordering-portal` into a new development directory. Ensure the repository is private. Fetch/pull latest `main`. The patch ZIP contains paths relative to the repository root; extract it and copy its files into the cloned repository, merging folders and replacing matching source files. Do not delete existing .git or private local configuration. If you prefer the existing non-Git folder, copy the patch into that folder and later upload the exact changed files via GitHub browser (preserving directory paths). Do NOT upload the whole ZIP as one file or create an extra SBKM/ subfolder.

The full ZIP is for a fresh working copy or backup; it contains a single SBKM/ root. If moving to that copy, copy your existing private `wrangler.jsonc` (and `.local` only if you want existing LOCAL test data). Don't copy old `dist` or `node_modules`. Keep the older folder for rollback. Do not import the original SQL seed again on the existing online database.

## Install, test, build
Open CMD by opening the working project folder in File Explorer, typing `cmd` in the address bar and pressing Enter. Run one command at a time:

```cmd
dir package.json
npm install
npm test
npm audit
npm run build
```

Expected v0.2.2 test count: 23 passing local tests. The Windows cleanup hook now waits for the test child process to exit and retries transient folder removal; verify on Windows. A clean modern Vite build is required before cloud deploy. Never run `npm audit fix --force` blindly.

Local preview: double-click START-SBKM.cmd. Open http://localhost:8787 and http://localhost:8787/sbkm. The legacy bundled React preview is for localhost only; the modern Vite build is the cloud frontend. The first local owner password is generated in the terminal for a fresh local database; this is not the live password.

## GitHub commit
In GitHub Desktop, inspect changed files and commit with message `SBKM v0.2.2 - December 2 mobile and ordering update`. Push to the existing private repo. Include the new package-lock.json created by npm install. Do not commit `.local`, .env, credentials, backups, dist, node_modules, or wrangler.jsonc. If using the browser, upload the patch content preserving root paths, plus your new package-lock.json. Avoid mixing changes from multiple PCs without pulling first.

## Cloudflare — update existing resources only
Keep the same Worker `sbkm-demo`, D1 `sbkm-demo`, R2 `sbkm-demo`, APP_SECRET and domain. No new Cloudflare database, bucket, Worker, subscription or GitHub repo is needed. Do not run migrations 001, 002 or 003 again on your existing cloud database.

Authenticate only if required:

```cmd
npx wrangler whoami
```
If logged out, use `npx wrangler login --device --browser=false`, follow the URL/code on the terminal, then run whoami again. Keep credentials and authorization codes private.

Prepare the local configuration automatically (does not contact Cloudflare):

```cmd
node scripts/prepare-cloud-config.mjs
```

If working on a new PC with no `wrangler.jsonc`, use the verified D1 ID for this existing demo:

```cmd
node scripts/prepare-cloud-config.mjs --database-id 29217594-7e18-48fb-9b00-3cbe365153a6
```

The script checks the Worker/database/bucket names, saves an ignored `.bak` copy if a config exists and adds private routes. It preserves existing environment settings and bindings. If your config contains comments or does not match, it stops without replacing it. Manually add `/my-account`, `/addresses`, `/delete-account` to `assets.run_worker_first` (plus existing paths); keep DB, MEDIA and ASSETS binding names and `nodejs_compat`. Existing `PUBLIC_ORIGIN` should be the actual live host for tracking emails. You can set it to your temporary Worker URL until custom domain is attached:

```cmd
node scripts/prepare-cloud-config.mjs --origin https://sbkm-demo.yapxyz19.workers.dev
```

### Export a real D1 backup before migration
Protect the demo using Cloudflare Access where possible before accepting any live data. Stop test traffic while upgrading. From CMD:

```cmd
mkdir "%USERPROFILE%\Documents\SBKM-Backups"
npx wrangler d1 export sbkm-demo --remote --output="%USERPROFILE%\Documents\SBKM-Backups\SBKM-before-v0.2.2-02Dec2026.sql"
```

Use a unique timestamp if repeating. Verify the backup file exists and secure it (encrypted storage, offline copy, never GitHub). R2 images are separate; preserve the bucket and copy objects independently if a media backup is required. The SQL export does not contain the image bytes or Worker secrets.

### Apply only the new additive migration

```cmd
npx wrangler d1 execute sbkm-demo --remote --file=db/004-december-update.sql
```

It creates monthly sequence, customer-profile, saved-address and privacy-request tables; adds settings; appends aliases to matching existing product IDs. Existing orders, images, prices and staff are not reseeded. Repeatable in local SQLite tests. The SQL file's alias updates can increment version once; reapplying without other edits does not increment again.

Readback:

```cmd
npx wrangler d1 execute sbkm-demo --remote --command="SELECT COUNT(*) AS products FROM products; SELECT COUNT(*) AS orders FROM orders; SELECT COUNT(*) AS staff FROM staff;"
```

The catalogue should remain 199 parent listings unless you have edited it. Previously saved orders must remain. Do not delete accounts to initialize an owner.

### Deploy the build

```cmd
npx wrangler deploy --dry-run
npx wrangler deploy
node scripts/cloud-smoke.mjs https://sbkm-demo.yapxyz19.workers.dev
```

If the smoke test encounters a Cloudflare Access redirect, use your approved browser and inspect the same paths. The script only reads; it does not create an order, owner or customer. On a successful test, health reports `version: 0.2.2`, `database: reachable`, `migration: 004 applied`. Check the Worker dashboard under Workers & Pages > sbkm-demo. A code rollback does not rollback D1; the additive migration is designed to coexist with the older version. Do not restore over newer live orders without reconciliation.

## Create online owner (only when staff count is zero)
The local owner/password does not exist automatically online. If a staff account is already present, use the existing login or a verified recovery procedure instead. Never delete all staff records.

1. Check `npx wrangler secret list`. Keep APP_SECRET unchanged. If missing, set a random secret with `node -e "console.log(require('node:crypto').randomBytes(32).toString('hex'))" | npx wrangler secret put APP_SECRET`. Never rotate an existing APP_SECRET casually; it protects receipts and PIN derivation.
2. Set a new high-entropy BOOTSTRAP_SECRET using `npx wrangler secret put BOOTSTRAP_SECRET` and store it privately. Use at least 32 random characters. Do not paste the value into GitHub or chat.
3. Type `powershell` in CMD and run the following separately:

```powershell
$env:SBKM_OWNER_LOGIN = "owner"
$env:SBKM_BOOTSTRAP_SECRET = [System.Net.NetworkCredential]::new("", (Read-Host "Enter bootstrap secret" -AsSecureString)).Password
$env:SBKM_OWNER_PASSWORD = [System.Net.NetworkCredential]::new("", (Read-Host "Choose temporary owner password (14+ chars)" -AsSecureString)).Password
node scripts/bootstrap-cloud.mjs https://sbkm-demo.yapxyz19.workers.dev
```

Expect `201`. If it fails, do not keep retrying: run `npx wrangler tail sbkm-demo --format=json` in another CMD and reproduce once; share only sanitized exception and incident reference. Native scrypt is a proposed runtime fix; no cloud execution has been verified. If the free CPU budget cannot handle secure KDF, do not weaken it. Consider suitable paid Workers or a reviewed managed authentication service. If bootstrap succeeded, remove only `BOOTSTRAP_SECRET` (`npx wrangler secret delete BOOTSTRAP_SECRET`) and clear the process variables (`Remove-Item Env:SBKM_BOOTSTRAP_SECRET, Env:SBKM_OWNER_PASSWORD, Env:SBKM_OWNER_LOGIN`). Sign in at `/sbkm`, change the temporary password, and log in again. Don't share the password.

## Custom domain and devices
Only after smoke and staff tests: Cloudflare Dashboard > Workers & Pages > sbkm-demo > Settings > Domains & Routes > Add > Custom Domain > `bkmasala.clickworthybydtc.com`, if not in use. Do not change apex DNS, mail routing or other Workers. Verify HTTPS and access rules. Update `PUBLIC_ORIGIN` to the custom domain and redeploy; test links. Do not use real customer information until all security and legal checks are complete.

Desktop/laptop: clone the same repo with GitHub Desktop and pull before code changes. Copy or regenerate local config as above, authorize Wrangler on that computer if you need to deploy. Commit/push lockfile and source, use one deployment coordinator at a time. iPhone/iPad/Android: open the same hosted URL; use staff panel to upload pictures and manage catalogue/orders. No Node/npm install, GitHub or Cloudflare CLI is needed on those devices for normal use. Orders and images are shared via D1/R2. A browser cart, local receipts and a secure login session are device-specific. Optional customer PIN enables cross-device access to linked orders. Do not expose order history by phone number alone. 

## Acceptance checklist before client demo
- Desktop and portrait mobile header: both announcements scroll; pause button; top-left hamburger; no bottom Browse menu; copyright centered.
- Search both Badiyan and Star Anise; test Hindi and Gujarati aliases.
- Place fictional order; confirm monthly ID; check saved order and PDF, plus account auto-enrollment; optional PIN; new-device login using PIN; guest checkout with an existing phone must not attach unauthorized past orders.
- Owner bootstrap, password change, secure login; check order search, status change and archive; protected API rejects anonymous users.
- Upload JPEG/PNG/WebP to a product; check cover, gallery, no reload; test iPhone picker and Safari. Up to four photos.
- Enter actual verified GSTIN/FSSAI/contact details; obtain owner approval for legal text and business policies. No fabricated registrations, prices, returns or delivery guarantees.
- Verify GA4/Clarity consent and mail only after configuring accounts. Keep payment/Meta API disabled until explicitly approved.
