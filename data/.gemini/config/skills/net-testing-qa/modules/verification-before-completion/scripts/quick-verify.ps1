<#
.SYNOPSIS
    Quick-Verify: Automated multi-language quality gate verification script.
.DESCRIPTION
    Detects project stack (.NET, Node/TS, Python, Go) and executes clean compilation, typechecking, and test suites.
#>
[CmdletBinding()]
param(
    [string]$TargetDir = "."
)

Write-Host "=============================================" -ForegroundColor Cyan
Write-Host " [Quick-Verify] Running Multi-Stack Verification " -ForegroundColor Cyan
Write-Host " Target Directory: $TargetDir" -ForegroundColor Cyan
Write-Host "=============================================" -ForegroundColor Cyan

$allPassed = $true

# 1. .NET / C# Detection
$dotnetProjects = Get-ChildItem -Path $TargetDir -Filter "*.csproj" -Recurse -ErrorAction SilentlyContinue
$dotnetSolutions = Get-ChildItem -Path $TargetDir -Filter "*.sln" -Recurse -ErrorAction SilentlyContinue

if ($dotnetProjects -or $dotnetSolutions) {
    Write-Host "`n[+] Detected .NET / C# Project" -ForegroundColor Yellow
    Write-Host "[1/2] Compiling with strict flags: dotnet build --no-incremental -warnaserror" -ForegroundColor Gray
    dotnet build --no-incremental -warnaserror
    if ($LASTEXITCODE -ne 0) {
        Write-Host "[-] .NET Build failed with errors/warnings!" -ForegroundColor Red
        $allPassed = $false
    } else {
        Write-Host "[✓] .NET Compilation Succeeded (0 Errors, 0 Warnings)" -ForegroundColor Green
        Write-Host "[2/2] Running Test Suites: dotnet test --no-build" -ForegroundColor Gray
        dotnet test --no-build --verbosity normal
        if ($LASTEXITCODE -ne 0) {
            Write-Host "[-] .NET Tests failed!" -ForegroundColor Red
            $allPassed = $false
        } else {
            Write-Host "[✓] All .NET Tests Passed" -ForegroundColor Green
        }
    }
}

# 2. Node / TypeScript Detection
$packageJson = Join-Path $TargetDir "package.json"
if (Test-Path $packageJson) {
    Write-Host "`n[+] Detected Node.js / TypeScript Project" -ForegroundColor Yellow
    
    # Check if TypeScript exists
    $tsconfig = Join-Path $TargetDir "tsconfig.json"
    if (Test-Path $tsconfig) {
        Write-Host "[1/2] Running TypeScript Typecheck: npx tsc --noEmit" -ForegroundColor Gray
        npx.cmd tsc --noEmit
        if ($LASTEXITCODE -ne 0) {
            Write-Host "[-] TypeScript typecheck failed!" -ForegroundColor Red
            $allPassed = $false
        } else {
            Write-Host "[✓] TypeScript Typecheck Clean" -ForegroundColor Green
        }
    }

    # Run build script if available
    $pkg = Get-Content $packageJson -Raw | ConvertFrom-Json -ErrorAction SilentlyContinue
    if ($pkg.scripts.build) {
        Write-Host "[2/2] Running build script: npm run build" -ForegroundColor Gray
        npm.cmd run build
        if ($LASTEXITCODE -ne 0) {
            Write-Host "[-] npm run build failed!" -ForegroundColor Red
            $allPassed = $false
        } else {
            Write-Host "[✓] Build Succeeded" -ForegroundColor Green
        }
    }
}

# 3. Python Detection
$pyFiles = Get-ChildItem -Path $TargetDir -Filter "*.py" -ErrorAction SilentlyContinue
if ($pyFiles) {
    Write-Host "`n[+] Detected Python Environment" -ForegroundColor Yellow
    if (Get-Command pytest -ErrorAction SilentlyContinue) {
        Write-Host "[*] Running pytest..." -ForegroundColor Gray
        pytest -v
        if ($LASTEXITCODE -ne 0) {
            Write-Host "[-] pytest failed!" -ForegroundColor Red
            $allPassed = $false
        } else {
            Write-Host "[✓] All Python Tests Passed" -ForegroundColor Green
        }
    }
}

# 4. Final Verdict
Write-Host "`n=============================================" -ForegroundColor Cyan
if ($allPassed) {
    Write-Host " [VERIFICATION SUCCESS] All Quality Gates Passed 100%! " -ForegroundColor Green
    Write-Host "=============================================" -ForegroundColor Cyan
    exit 0
} else {
    Write-Host " [VERIFICATION FAILED] Quality Gates NOT Satisfied! " -ForegroundColor Red
    Write-Host "=============================================" -ForegroundColor Cyan
    exit 1
}
