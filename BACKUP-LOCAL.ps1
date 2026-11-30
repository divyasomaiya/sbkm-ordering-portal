Set-Location $PSScriptRoot
$secure = Read-Host 'Backup passphrase (at least 14 characters; keep it safe)' -AsSecureString
$ptr = [Runtime.InteropServices.Marshal]::SecureStringToBSTR($secure)
try {
  $env:SBKM_BACKUP_PASSPHRASE = [Runtime.InteropServices.Marshal]::PtrToStringBSTR($ptr)
  node scripts/backup-local.mjs backup
  if ($LASTEXITCODE -ne 0) { throw 'Backup failed.' }
} finally {
  Remove-Item Env:SBKM_BACKUP_PASSPHRASE -ErrorAction SilentlyContinue
  [Runtime.InteropServices.Marshal]::ZeroFreeBSTR($ptr)
}
