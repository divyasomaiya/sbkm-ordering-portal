# Backups and recovery

Cloudflare D1 Time Travel is a rolling recovery window, not an independent export or retention policy. The demo is local only until deployed. The live D1 database will be separate. Offline copies contain private customer records; encrypt and restrict access.

## Local demo (implemented and tested)

Open PowerShell in project folder and run `./BACKUP-LOCAL.ps1` if local policy allows scripts. It asks for a private passphrase and creates an encrypted timestamped backup under `backups/`. Do not disable organizational security policy; if scripts cannot run, use a trusted terminal to provide SBKM_BACKUP_PASSPHRASE in its process environment and invoke `node scripts/backup-local.mjs backup`. Keep passphrase in a password manager. Copy the encrypted archive to a separate offline drive. It includes a consistent SQLite snapshot, local app secret, and local media; it does not include the plaintext password file. This is a local demo archive, not a cloud D1 dump.

Restore: set the same passphrase in the process environment, run `node scripts/backup-local.mjs restore "path/to/backup.backup" "new-restore-folder"`. The destination must not exist. Integrity is checked and live `.local` is not overwritten. To use the restored demo, stop the server, keep a copy of original `.local` and move the restored folder to `.local` in a separate copy of the project. Staff login remains the one from the original database. If password has been lost, use appropriate authorized recovery; no backdoor account exists. Test restore before trusting backups. Never delete live data to make space before verifying backup and business retention rules.

## Cloud deployment (manual procedure, not yet automated)

After binding D1, take daily independent SQL exports:

```cmd
npx wrangler d1 export sbkm-demo --remote --output=SBKM-db-YYYY-MM-DD_HH-MM-SS.sql
```

Use a unique timestamp. The SQL contains confidential records and hashes. Store in an encrypted offline archive and authorized private backup storage. Copy R2 media objects to a private backup destination (download from dashboard or use a properly scoped R2/S3 tool). Preserve a media manifest and protected secret recovery plan. Do not put SQL/credentials in GitHub.

Test restoration into a NEW D1 database with no live bindings:

```cmd
npx wrangler d1 create sbkm-restore-check
npx wrangler d1 execute sbkm-restore-check --remote --file=SBKM-db-YYYY-MM-DD_HH-MM-SS.sql
```

Check row counts, orders, catalogue variants and image keys. Verify selected R2 assets and sample order recovery. Bind restored database only after explicit approval and reconciliation with orders received since the snapshot. Exact exports and billing limits must be tested after deployment. Keep 7-day automatic Time Travel, daily independent cloud exports and weekly encrypted offline copies; schedule automation only once real credentials, retention policy and failure alerts are configured. This release does not configure scheduled cloud backups.
