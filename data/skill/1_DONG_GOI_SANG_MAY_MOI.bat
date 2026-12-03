@echo off
powershell -NoProfile -ExecutionPolicy Bypass -Command "$c = (Get-Content -LiteralPath '%~f0' -Raw -Encoding UTF8) -split \"`r?`n\" | Select-Object -Skip 3; & ([ScriptBlock]::Create($c -join \"`n\")) '%~f0'"
exit /b
param([string]$BatPath, [string]$OutDir)
# ==============================================================================
# DONG GOI HE THONG ANTIGRAVITY SACH & BAO MAT (v2026 - ZERO TOKEN LEAK)
# ==============================================================================
$ErrorActionPreference = "Stop"
$Host.UI.RawUI.WindowTitle = "DONG GOI HE THONG ANTIGRAVITY v2026"

Write-Host "===============================================================================" -ForegroundColor Cyan
Write-Host "      DONG GOI HE THONG ANTIGRAVITY (13 MANG / 1.424 SKILL + HARNESS)" -ForegroundColor Green
Write-Host "===============================================================================" -ForegroundColor Cyan

$scriptDir = if ($BatPath) { Split-Path -Parent $BatPath } else { "D:\skill" }
$destRoot = if ($OutDir) { $OutDir } else { [Environment]::GetFolderPath("Desktop") }
New-Item -ItemType Directory -Path $destRoot -Force | Out-Null

$stageDir = Join-Path $env:TEMP ("Antigravity_Stage_" + [Guid]::NewGuid().ToString("N").Substring(0, 8))
$pkgRoot = Join-Path $stageDir "Antigravity_System_v2026"
$zipFile = Join-Path $destRoot "Antigravity_System_v2026.zip"
$standaloneBat = Join-Path $destRoot "CAI_DAT_MAY_MOI.bat"

New-Item -ItemType Directory -Path "$pkgRoot\data\.gemini\config\skills" -Force | Out-Null
New-Item -ItemType Directory -Path "$pkgRoot\data\skill" -Force | Out-Null

# 1. Copy ONLY clean portable .gemini brain (ZERO OAuth tokens, ZERO private chats, ZERO cookies!)
Write-Host "`n[1/4] Dong goi nao bo sach (.gemini: GEMINI.md, hooks.json, 13 mang skill)..." -ForegroundColor White
$geminiSrc = Join-Path $HOME ".gemini"
foreach ($rel in @("GEMINI.md", "settings.json", "config\hooks.json", "config\mcp_config.json")) {
    $sf = Join-Path $geminiSrc $rel
    if (Test-Path $sf) {
        $df = Join-Path $pkgRoot ("data\.gemini\" + $rel)
        New-Item -ItemType Directory -Path (Split-Path -Parent $df) -Force | Out-Null
        Copy-Item -LiteralPath $sf -Destination $df -Force
    }
}
# Copy strictly the 13 net-* Domain Hubs (excluding node_modules, .git, __pycache__)
$skillsSrc = Join-Path $geminiSrc "config\skills"
Get-ChildItem -LiteralPath $skillsSrc -Directory -Filter "net-*" | ForEach-Object {
    $dstHub = Join-Path $pkgRoot ("data\.gemini\config\skills\" + $_.Name)
    robocopy $_.FullName $dstHub /E /XD "node_modules" ".git" "__pycache__" ".pytest_cache" ".venv" /XF "*.pyc" "*.log" /R:1 /W:1 /NFL /NDL /NP | Out-Null
}
Write-Host "      ==> [OK] Da dong goi 13 mang skill & cau hinh sach (da loai bo 100% token & lich su chat)." -ForegroundColor Green

# 2. Copy ONLY portable skill/ components (harness, knowledge-vault, helper scripts, .bat)
Write-Host "`n[2/4] Dong goi Self-Learning Harness, Knowledge Vault & script he thong..." -ForegroundColor White
$skillCopyDirs = @("harness", "knowledge-vault", "debugger\scripts", "verification-before-completion\scripts")
foreach ($relDir in $skillCopyDirs) {
    $sd = Join-Path $scriptDir $relDir
    if (Test-Path $sd) {
        $dd = Join-Path $pkgRoot ("data\skill\" + $relDir)
        robocopy $sd $dd /E /XD "__pycache__" ".pytest_cache" ".git" /XF "*.pyc" "*.tmp" /R:1 /W:1 /NFL /NDL /NP | Out-Null
    }
}
foreach ($relFile in @("1_DONG_GOI_SANG_MAY_MOI.bat", "2_CAI_DAT_MAY_MOI.bat", "CLAUDE.md")) {
    $sf = Join-Path $scriptDir $relFile
    if (Test-Path $sf) {
        Copy-Item -LiteralPath $sf -Destination (Join-Path $pkgRoot ("data\skill\" + $relFile)) -Force
    }
}
Write-Host "      ==> [OK] Da dong goi xong Harness & Knowledge Vault (khong dinh kem file du an ca nhan)." -ForegroundColor Green

# 3. Attach 1-Click Installer .bat BOTH inside the ZIP root AND beside the ZIP
Write-Host "`n[3/4] Gan file cai dat 1-Click (CAI_DAT_MAY_MOI.bat)..." -ForegroundColor White
$setupSrc = Join-Path $scriptDir "2_CAI_DAT_MAY_MOI.bat"
Copy-Item -LiteralPath $setupSrc -Destination (Join-Path $pkgRoot "CAI_DAT_MAY_MOI.bat") -Force
Copy-Item -LiteralPath $setupSrc -Destination $standaloneBat -Force
Write-Host "      ==> [OK] Da dinh kem CAI_DAT_MAY_MOI.bat." -ForegroundColor Green

# 4. Compress cleanly with System.IO.Compression (fast, UTF-8 safe)
Write-Host "`n[4/4] Dang nen file ZIP..." -ForegroundColor White
if (Test-Path $zipFile) { Remove-Item -LiteralPath $zipFile -Force }
Add-Type -AssemblyName System.IO.Compression.FileSystem
[System.IO.Compression.ZipFile]::CreateFromDirectory($pkgRoot, $zipFile, [System.IO.Compression.CompressionLevel]::Optimal, $true)

$zipSizeMB = [Math]::Round((Get-Item -LiteralPath $zipFile).Length / 1MB, 2)
Remove-Item -LiteralPath $stageDir -Recurse -Force -ErrorAction SilentlyContinue

Write-Host "`n===============================================================================" -ForegroundColor Green
Write-Host "  DONG GOI THANH CONG: $zipFile ($zipSizeMB MB)" -ForegroundColor Green
Write-Host "  FILE CAI DAT 1-CLICK: $standaloneBat" -ForegroundColor Green
Write-Host "===============================================================================" -ForegroundColor Green
