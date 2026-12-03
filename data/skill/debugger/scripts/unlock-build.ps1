<#
.SYNOPSIS
    Unlock-Build: Detects and terminates processes locking build artifacts and runs a clean rebuild.
.DESCRIPTION
    Kills dangling processes locking .dll/.pdb in bin/obj, purges build cache, and runs dotnet build --no-incremental -warnaserror.
.PARAMETER AppName
    Optional specific app name to terminate.
.PARAMETER CleanCache
    Purges bin and obj directories if set (default: true).
#>
[CmdletBinding()]
param(
    [string]$AppName = "",
    [switch]$CleanCache = $true
)

Write-Host "========================================" -ForegroundColor Cyan
Write-Host " [Unlock-Build] Checking Process Locks " -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan

# Known candidate processes that frequently lock .NET artifacts on Windows
$lockCandidates = @("dotnet", "testhost", "VBCSCompiler", "iisexpress", "w3wp")
if ($AppName) { $lockCandidates += $AppName }

foreach ($proc in $lockCandidates) {
    $found = Get-Process -Name $proc -ErrorAction SilentlyContinue
    if ($found) {
        Write-Host "[-] Terminating locking process: $proc (PID: $($found.Id -join ', '))" -ForegroundColor Yellow
        Stop-Process -Name $proc -Force -ErrorAction SilentlyContinue
    }
}

if ($CleanCache) {
    Write-Host "[*] Purging bin and obj caches..." -ForegroundColor Cyan
    Get-ChildItem -Directory -Recurse -Filter "bin" -ErrorAction SilentlyContinue | Remove-Item -Recurse -Force -ErrorAction SilentlyContinue
    Get-ChildItem -Directory -Recurse -Filter "obj" -ErrorAction SilentlyContinue | Remove-Item -Recurse -Force -ErrorAction SilentlyContinue
}

Write-Host "[*] Executing Clean Rebuild: dotnet build --no-incremental -warnaserror" -ForegroundColor Green
dotnet build --no-incremental -warnaserror
$buildExit = $LASTEXITCODE

if ($buildExit -eq 0) {
    Write-Host "`n[SUCCESS] Build unlocked and compiled with 0 errors and 0 warnings!" -ForegroundColor Green
} else {
    Write-Host "`n[FAILED] Build failed with exit code $buildExit." -ForegroundColor Red
}
exit $buildExit
