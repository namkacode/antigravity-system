param(
    [string]$Message = ("Sync Antigravity system " + (Get-Date -Format "yyyy-MM-dd HH:mm")),
    [switch]$NoPush
)

$ErrorActionPreference = "Stop"
$repoRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$skillSrcRoot = Split-Path -Parent $repoRoot
$geminiSrc = Join-Path $HOME ".gemini"
$agentsSkillsSrc = Join-Path $HOME ".agents\skills"

Write-Host "=== [1/4] Dong bo .gemini (GEMINI.md, hooks, mcp, 13 mang net-*) ===" -ForegroundColor Cyan
$geminiDst = Join-Path $repoRoot "data\.gemini"
New-Item -ItemType Directory -Path (Join-Path $geminiDst "config\skills") -Force | Out-Null

foreach ($rel in @("GEMINI.md", "settings.json", "config\hooks.json", "config\mcp_config.json")) {
    $sf = Join-Path $geminiSrc $rel
    if (Test-Path -LiteralPath $sf) {
        $df = Join-Path $geminiDst $rel
        New-Item -ItemType Directory -Path (Split-Path -Parent $df) -Force | Out-Null
        Copy-Item -LiteralPath $sf -Destination $df -Force
    }
}

$skillsSrc = Join-Path $geminiSrc "config\skills"
$skillsDst = Join-Path $geminiDst "config\skills"
$activeHubs = @()
Get-ChildItem -LiteralPath $skillsSrc -Directory -Filter "net-*" | ForEach-Object {
    $activeHubs += $_.Name
    $dstHub = Join-Path $skillsDst $_.Name
    & robocopy $_.FullName $dstHub /MIR /XD "node_modules" ".git" "__pycache__" ".pytest_cache" ".venv" "venv" /XF "*.pyc" "*.pyo" "*.log" ".env" ".env.local" "*.pem" "*.key" /R:1 /W:1 /NFL /NDL /NP | Out-Null
    if ($LASTEXITCODE -ge 8) { throw "Robocopy failed for $($_.Name) with exit code $LASTEXITCODE" }
}
Get-ChildItem -LiteralPath $skillsDst -Directory -Filter "net-*" -ErrorAction SilentlyContinue | Where-Object { $activeHubs -notcontains $_.Name } | Remove-Item -Recurse -Force

if (Test-Path -LiteralPath $agentsSkillsSrc) {
    $agentsDst = Join-Path $repoRoot "data\.agents\skills"
    New-Item -ItemType Directory -Path $agentsDst -Force | Out-Null
    & robocopy $agentsSkillsSrc $agentsDst /MIR /XD "node_modules" ".git" "__pycache__" ".pytest_cache" ".venv" /XF "*.pyc" "*.log" ".env" /R:1 /W:1 /NFL /NDL /NP | Out-Null
    if ($LASTEXITCODE -ge 8) { throw "Robocopy failed for .agents\skills with exit code $LASTEXITCODE" }
}

Write-Host "=== [2/4] Dong bo D:\skill (harness, knowledge-vault, scripts, .bat) ===" -ForegroundColor Cyan
$skillDst = Join-Path $repoRoot "data\skill"
New-Item -ItemType Directory -Path $skillDst -Force | Out-Null

foreach ($relDir in @("harness", "knowledge-vault", "debugger\scripts", "verification-before-completion\scripts")) {
    $sd = Join-Path $skillSrcRoot $relDir
    if (Test-Path -LiteralPath $sd) {
        $dd = Join-Path $skillDst $relDir
        New-Item -ItemType Directory -Path $dd -Force | Out-Null
        & robocopy $sd $dd /MIR /XD "__pycache__" ".pytest_cache" ".git" /XF "*.pyc" "*.tmp" /R:1 /W:1 /NFL /NDL /NP | Out-Null
        if ($LASTEXITCODE -ge 8) { throw "Robocopy failed for $relDir with exit code $LASTEXITCODE" }
    }
}

foreach ($relFile in @("1_DONG_GOI_SANG_MAY_MOI.bat", "2_CAI_DAT_MAY_MOI.bat", "CLAUDE.md")) {
    $sf = Join-Path $skillSrcRoot $relFile
    if (Test-Path -LiteralPath $sf) {
        Copy-Item -LiteralPath $sf -Destination (Join-Path $skillDst $relFile) -Force
    }
}
Copy-Item -LiteralPath (Join-Path $skillSrcRoot "2_CAI_DAT_MAY_MOI.bat") -Destination (Join-Path $repoRoot "CAI_DAT_MAY_MOI.bat") -Force

if ($NoPush) {
    Write-Host "=== [OK] Dong bo cuc bo hoan tat (-NoPush) ===" -ForegroundColor Green
    exit 0
}

Write-Host "=== [3/4] Git add & commit ===" -ForegroundColor Cyan
Push-Location $repoRoot
try {
    git add -A
    $status = git status --porcelain
    if (-not $status) {
        Write-Host "Khong co thay doi nao de commit." -ForegroundColor Yellow
        exit 0
    }
    git commit -m $Message
    Write-Host "=== [4/4] Git push origin main ===" -ForegroundColor Cyan
    git push -u origin main
    Write-Host "=== [OK] Da day he thong len GitHub thanh cong! ===" -ForegroundColor Green
} finally {
    Pop-Location
}
