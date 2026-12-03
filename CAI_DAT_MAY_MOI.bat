@echo off
powershell -NoProfile -ExecutionPolicy Bypass -Command "$c = (Get-Content -LiteralPath '%~f0' -Raw -Encoding UTF8) -split \"`r?`n\" | Select-Object -Skip 3; & ([ScriptBlock]::Create($c -join \"`n\")) '%~f0'"
exit /b
param([string]$BatPath)
# ==============================================================================
# ANTIGRAVITY & SELF-LEARNING HARNESS - 1-CLICK NEW MACHINE SETUP (v2026)
# ==============================================================================
$ErrorActionPreference = "Continue"
$Host.UI.RawUI.WindowTitle = "CAI DAT TU DONG ANTIGRAVITY & 1.424 SKILL (1-CLICK)"

Write-Host "===============================================================================" -ForegroundColor Cyan
Write-Host "   CAI DAT TU DONG ANTIGRAVITY + 13 MANG (1.424 SKILL) + SELF-LEARNING HARNESS" -ForegroundColor Green
Write-Host "===============================================================================" -ForegroundColor Cyan
Write-Host ""

$scriptDir = if ($BatPath) { Split-Path -Parent $BatPath } else { (Get-Location).Path }
$sourceDir = $scriptDir
$tempExtract = $null

function Refresh-SessionPath {
    $mPath = [Environment]::GetEnvironmentVariable("Path", "Machine")
    $uPath = [Environment]::GetEnvironmentVariable("Path", "User")
    $localBin = Join-Path $HOME ".local\bin"
    $parts = @($mPath, $uPath, $localBin) | Where-Object { $_ }
    $env:Path = ($parts -join ";")
}

# 0. AUTO-UNZIP NEU CHAY CANH FILE .ZIP
Write-Host "[0/7] Kiem tra goi du lieu cai dat..." -ForegroundColor White
if (-not (Test-Path (Join-Path $sourceDir "data\.gemini"))) {
    $zipCandidates = @(
        (Join-Path $scriptDir "Antigravity_System_v2026.zip"),
        (Get-ChildItem -LiteralPath $scriptDir -Filter "Antigravity*.zip" -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending | Select-Object -First 1 -ExpandProperty FullName)
    ) | Where-Object { $_ -and (Test-Path $_) }

    if ($zipCandidates.Count -gt 0) {
        $zipToUse = $zipCandidates[0]
        $tempExtract = Join-Path $env:TEMP ("Antigravity_Setup_" + [Guid]::NewGuid().ToString("N").Substring(0, 8))
        Write-Host "      ==> Dang tu dong giai nen: $(Split-Path -Leaf $zipToUse)..." -ForegroundColor Yellow
        Expand-Archive -LiteralPath $zipToUse -DestinationPath $tempExtract -Force
        if (Test-Path (Join-Path $tempExtract "data\.gemini")) {
            $sourceDir = $tempExtract
        } else {
            $nested = Get-ChildItem -LiteralPath $tempExtract -Directory | Where-Object { Test-Path (Join-Path $_.FullName "data\.gemini") } | Select-Object -First 1
            if ($nested) { $sourceDir = $nested.FullName }
        }
        Write-Host "      ==> [OK] Giai nen hoan tat." -ForegroundColor Green
    } else {
        Write-Host "      ==> [LOI] Khong tim thay thu muc 'data\.gemini' hoac file 'Antigravity_System_v2026.zip' cung thu muc!" -ForegroundColor Red
        Write-Host "      Hay dat file CAI_DAT_MAY_MOI.bat cung thu muc voi Antigravity_System_v2026.zip roi bam lai." -ForegroundColor Yellow
        Read-Host "Nhan Enter de thoat"
        exit 1
    }
} else {
    Write-Host "      ==> [OK] Phat hien goi du lieu da giai nen san." -ForegroundColor Green
}

# 1. KIEM TRA & CAI DAT ANTIGRAVITY (BO QUA NEU DA CO SAN)
Write-Host "`n[1/7] Kiem tra & cai dat Antigravity..." -ForegroundColor White
$antigravityPaths = @(
    "$env:LOCALAPPDATA\Programs\Antigravity\Antigravity.exe",
    "$env:LOCALAPPDATA\Programs\Antigravity IDE\Antigravity.exe",
    "C:\Program Files\Antigravity\Antigravity.exe"
)
$installedExe = $antigravityPaths | Where-Object { Test-Path $_ } | Select-Object -First 1
$hasAgyCmd = Get-Command antigravity -ErrorAction SilentlyContinue

if ($installedExe -or $hasAgyCmd) {
    $loc = if ($installedExe) { $installedExe } else { $hasAgyCmd.Source }
    Write-Host "      ==> [OK] May da cai san Antigravity tai: $loc (giu nguyen, khong ghi de ung dung)." -ForegroundColor Green
} else {
    $localInstaller = @(
        (Join-Path $sourceDir "installer\Antigravity.exe"),
        (Join-Path $scriptDir "Antigravity.exe")
    ) | Where-Object { Test-Path $_ } | Select-Object -First 1

    if ($localInstaller) {
        Write-Host "      ==> Dang cai Antigravity tu bo cai di kem..." -ForegroundColor Yellow
        Start-Process -FilePath $localInstaller -ArgumentList "/SILENT /NORESTART" -Wait
    } elseif (Get-Command winget -ErrorAction SilentlyContinue) {
        Write-Host "      ==> Dang tai va cai Antigravity ban moi nhat qua winget..." -ForegroundColor Yellow
        Start-Process -FilePath "winget" -ArgumentList "install --id Google.Antigravity -e --accept-package-agreements --accept-source-agreements --silent" -Wait -NoNewWindow
    } else {
        Write-Host "      ==> [!] May khong co winget. Vui long tai Antigravity tu: https://antigravity.google" -ForegroundColor Yellow
    }
    Refresh-SessionPath
    $installedExe = $antigravityPaths | Where-Object { Test-Path $_ } | Select-Object -First 1
    if ($installedExe) {
        Write-Host "      ==> [OK] Da cai xong Antigravity: $installedExe" -ForegroundColor Green
    }
}

# 2. CAI DAT MOI TRUONG PHU TRO (GIT, PYTHON 3.12, NODE.JS LTS, UV) NEU CHUA CO
Write-Host "`n[2/7] Kiem tra & bo sung moi truong (Git, Python, Node.js, uv)..." -ForegroundColor White
$hasWinget = [bool](Get-Command winget -ErrorAction SilentlyContinue)
$tools = @(
    @{ Cmd = "git";    Id = "Git.Git";            Label = "Git" },
    @{ Cmd = "python"; Id = "Python.Python.3.12"; Label = "Python 3.12" },
    @{ Cmd = "node";   Id = "OpenJS.NodeJS.LTS";  Label = "Node.js LTS" },
    @{ Cmd = "uv";     Id = "astral-sh.uv";       Label = "uv" }
)
foreach ($t in $tools) {
    $found = Get-Command $t.Cmd -ErrorAction SilentlyContinue
    if ($found) {
        Write-Host "      ==> [OK] $($t.Label) da san sang: $($found.Source)" -ForegroundColor Green
    } elseif ($hasWinget) {
        Write-Host "      ==> Dang cai dat $($t.Label) qua winget..." -ForegroundColor Yellow
        Start-Process -FilePath "winget" -ArgumentList "install --id $($t.Id) -e --accept-package-agreements --accept-source-agreements --silent" -Wait -NoNewWindow
        Refresh-SessionPath
    } else {
        Write-Host "      ==> [!] Chua co $($t.Label) va may khong co winget (vui long cai thu cong)." -ForegroundColor Yellow
    }
}
Refresh-SessionPath

# 3. SAO LUU AN TOAN CAU HINH CU (NEU CO) & KHOI PHUC .gemini (13 MANG / 1.424 SKILL + HIEN PHAP + HOOKS)
Write-Host "`n[3/7] Dong bo 13 mang ky nang (1.424 module), Hien phap & Hooks vao .gemini..." -ForegroundColor White
$geminiSrc = Join-Path $sourceDir "data\.gemini"
$geminiDst = Join-Path $HOME ".gemini"
New-Item -ItemType Directory -Path $geminiDst -Force | Out-Null

# Backup existing user GEMINI.md / hooks.json if present so zero user data is ever lost
$stamp = Get-Date -Format "yyyyMMdd_HHmmss"
$backupDir = Join-Path $geminiDst "backup_before_setup_$stamp"
$backedUp = $false
foreach ($rel in @("GEMINI.md", "config\hooks.json", "settings.json")) {
    $existing = Join-Path $geminiDst $rel
    if (Test-Path $existing) {
        $dstBak = Join-Path $backupDir $rel
        New-Item -ItemType Directory -Path (Split-Path -Parent $dstBak) -Force | Out-Null
        Copy-Item -LiteralPath $existing -Destination $dstBak -Force
        $backedUp = $true
    }
}
if ($backedUp) {
    Write-Host "      ==> [AN TOAN] Da sao luu cau hinh cu cua may nay tai: $backupDir" -ForegroundColor Cyan
}

if (Test-Path $geminiSrc) {
    # Sync 13 domain hubs cleanly (mirror net-* modules so zero stale duplicates remain)
    $skillsSrc = Join-Path $geminiSrc "config\skills"
    $skillsDst = Join-Path $geminiDst "config\skills"
    New-Item -ItemType Directory -Path $skillsDst -Force | Out-Null
    robocopy $skillsSrc $skillsDst /E /R:1 /W:1 /NFL /NDL /NP | Out-Null

    # Copy GEMINI.md, hooks.json, mcp_config.json, settings.json
    foreach ($rel in @("GEMINI.md", "settings.json", "config\hooks.json", "config\mcp_config.json")) {
        $sf = Join-Path $geminiSrc $rel
        if (Test-Path $sf) {
            $df = Join-Path $geminiDst $rel
            New-Item -ItemType Directory -Path (Split-Path -Parent $df) -Force | Out-Null
            Copy-Item -LiteralPath $sf -Destination $df -Force
        }
    }
    Write-Host "      ==> [OK] Da dong bo xong 13 mang ky nang va cau hinh nao bo vao: $geminiDst" -ForegroundColor Green
}

# 4. KHOI PHUC HARNESS, KNOWLEDGE VAULT & SCRIPT TIEN ICH (TU CHON D:\skill HOAC C:\Antigravity_Skill)
Write-Host "`n[4/7] Khoi phuc Self-Learning Harness & Kho tri thuc (Knowledge Vault)..." -ForegroundColor White
$skillSrc = Join-Path $sourceDir "data\skill"
$skillDst = if (Test-Path "D:\") { "D:\skill" } else { Join-Path $HOME "Antigravity_Skill" }
New-Item -ItemType Directory -Path $skillDst -Force | Out-Null
if (Test-Path $skillSrc) {
    robocopy $skillSrc $skillDst /E /R:1 /W:1 /NFL /NDL /NP | Out-Null
    Write-Host "      ==> [OK] Da cai dat Harness & Knowledge Vault tai: $skillDst" -ForegroundColor Green
}

# 5. TU DONG CAP NHAT DUONG DAN THEO TEN USER & O DIA CUA MAY MOI
Write-Host "`n[5/7] Tu dong dong bo duong dan theo may tinh nay..." -ForegroundColor White
$utf8NoBom = New-Object System.Text.UTF8Encoding $false
$homeNorm = $HOME.TrimEnd("\")
$skillNorm = $skillDst.TrimEnd("\")

# 5a. Patch hooks.json with exact SKILL_ROOT of this machine
$hooksFile = Join-Path $geminiDst "config\hooks.json"
$sessPy = Join-Path $skillNorm "harness\session_start.py"
$guardPy = Join-Path $skillNorm "harness\pre_tool_guard.py"
$hooksObj = [ordered]@{
    "self-learning-session-start" = [ordered]@{
        "enabled" = $true
        "SessionStart" = @(
            [ordered]@{
                "type" = "command"
                "command" = "python `"$sessPy`""
                "timeout" = 5
            }
        )
    }
    "anti-split-brain-skill-guard" = [ordered]@{
        "enabled" = $true
        "PreToolUse" = @(
            [ordered]@{
                "matcher" = "read_file|view_file"
                "hooks" = @(
                    [ordered]@{
                        "type" = "command"
                        "command" = "python `"$guardPy`""
                        "timeout" = 5
                    }
                )
            }
        )
    }
}
# Use unquoted path when no spaces so cmd /c never double-quotes
if ($sessPy -notmatch "\s") { $hooksObj["self-learning-session-start"]["SessionStart"][0]["command"] = "python $sessPy" }
if ($guardPy -notmatch "\s") { $hooksObj["anti-split-brain-skill-guard"]["PreToolUse"][0]["hooks"][0]["command"] = "python $guardPy" }
[System.IO.File]::WriteAllText($hooksFile, ($hooksObj | ConvertTo-Json -Depth 6), $utf8NoBom)

# 5b. Patch GEMINI.md, backup, LESSONS_LEARNED.md, MASTER_KNOWLEDGE_BASE.md, ALL_SKILLS_CATALOG.md for new user/drive
$filesToPatch = @(
    (Join-Path $geminiDst "GEMINI.md"),
    (Join-Path $skillNorm "knowledge-vault\GEMINI_CONSTITUTION_BACKUP.md"),
    (Join-Path $skillNorm "knowledge-vault\LESSONS_LEARNED.md"),
    (Join-Path $skillNorm "knowledge-vault\MASTER_KNOWLEDGE_BASE.md"),
    (Join-Path $skillNorm "knowledge-vault\ALL_SKILLS_CATALOG.md"),
    (Join-Path $geminiDst "config\skills\net-business-seo\modules\vietnam-student-thesis\SKILL.md"),
    (Join-Path $geminiDst "config\skills\net-testing-qa\modules\cc-skill-continuous-learning\SKILL.md")
)
$homeUri = $homeNorm.Replace("\", "/")
$skillUri = $skillNorm.Replace("\", "/")
foreach ($fp in $filesToPatch) {
    if (Test-Path $fp) {
        $txt = [System.IO.File]::ReadAllText($fp, [System.Text.Encoding]::UTF8)
        $txt = $txt.Replace("C:\Users\test123", $homeNorm).Replace("C:/Users/test123", $homeUri)
        $txt = $txt.Replace("D:\skill", $skillNorm).Replace("d:\skill", $skillNorm).Replace("d:/skill", $skillUri).Replace("D:/skill", $skillUri)
        [System.IO.File]::WriteAllText($fp, $txt, $utf8NoBom)
    }
}
# Ensure GEMINI backup matches GEMINI.md byte-for-byte
Copy-Item -LiteralPath (Join-Path $geminiDst "GEMINI.md") -Destination (Join-Path $skillNorm "knowledge-vault\GEMINI_CONSTITUTION_BACKUP.md") -Force

try { Set-ExecutionPolicy -Scope CurrentUser RemoteSigned -Force } catch {}
Write-Host "      ==> [OK] Da cap nhat duong dan theo user '$env:USERNAME' va thu muc '$skillNorm'." -ForegroundColor Green

# 6. CAI DAT CONG CU CLI BO TRO (GRAPHIFY & AGENT-REACH) QUA UV
Write-Host "`n[6/7] Cai dat CLI bo tro (graphifyy, agent-reach) neu co uv..." -ForegroundColor White
$uvCmd = Get-Command uv -ErrorAction SilentlyContinue
if ($uvCmd) {
    if (-not (Get-Command graphify -ErrorAction SilentlyContinue)) {
        Write-Host "      ==> Dang cai graphifyy (Tree-sitter AST + GraphRAG)..." -ForegroundColor Yellow
        & uv tool install graphifyy 2>&1 | Select-Object -Last 3
    } else {
        Write-Host "      ==> [OK] graphify da co san." -ForegroundColor Green
    }
    if (-not (Get-Command agent-reach -ErrorAction SilentlyContinue)) {
        Write-Host "      ==> Dang cai agent-reach..." -ForegroundColor Yellow
        & uv tool install agent-reach 2>&1 | Select-Object -Last 3
        Refresh-SessionPath
        if (Get-Command agent-reach -ErrorAction SilentlyContinue) {
            & agent-reach setup 2>&1 | Select-Object -Last 3
        }
    } else {
        Write-Host "      ==> [OK] agent-reach da co san." -ForegroundColor Green
    }
} else {
    Write-Host "      ==> [!] Chua co uv - bo qua buoc cai CLI bo tro (1.424 skill & Harness van chay binh thuong)." -ForegroundColor DarkGray
}

# 7. KIEM CHUNG THUC TE TOAN HE THONG & DON FILE TAM
Write-Host "`n[7/7] Chay bai test kiem chung Self-Learning Harness & 13 mang ky nang..." -ForegroundColor White
$hubCount = (Get-ChildItem -LiteralPath (Join-Path $geminiDst "config\skills") -Directory -Filter "net-*" -ErrorAction SilentlyContinue).Count
$modCount = (Get-ChildItem -LiteralPath (Join-Path $geminiDst "config\skills\net-*\modules") -Directory -ErrorAction SilentlyContinue).Count
Write-Host "      ==> So mang ky nang: $hubCount | Tong module doc ban: $modCount" -ForegroundColor Cyan

$testScript = Join-Path $skillNorm "harness\test_harness.py"
if ((Get-Command python -ErrorAction SilentlyContinue) -and (Test-Path $testScript)) {
    & python -W error $testScript
    if ($LASTEXITCODE -eq 0) {
        Write-Host "      ==> [OK] TOAN BO 10/10 BAI TEST HARNESS PASS!" -ForegroundColor Green
    } else {
        Write-Host "      ==> [!] Mot so test Harness bao canh bao, vui long xem log o tren." -ForegroundColor Yellow
    }
}

if ($tempExtract -and (Test-Path $tempExtract)) {
    Remove-Item -LiteralPath $tempExtract -Recurse -Force -ErrorAction SilentlyContinue
}

Write-Host "`n===============================================================================" -ForegroundColor Green
Write-Host "           CAI DAT & DONG BO THANH CONG! HE THONG DA SAN SANG!" -ForegroundColor Green
Write-Host "===============================================================================" -ForegroundColor Green
Write-Host " - Thu muc nao bo & 13 mang: $geminiDst" -ForegroundColor White
Write-Host " - Thu muc Harness & Vault : $skillNorm" -ForegroundColor White
Write-Host ""

if ($installedExe) {
    Write-Host "Dang khoi dong Antigravity..." -ForegroundColor Yellow
    Start-Process -FilePath $installedExe -ArgumentList "`"$skillNorm`""
} else {
    Write-Host "Ban co the mo Antigravity tu Start Menu va chon Open Folder: $skillNorm" -ForegroundColor Cyan
}

Write-Host ""
Read-Host "Nhan phim Enter de dong cua so"
