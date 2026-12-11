# AI Creator Agency installer for Windows.
# irm https://raw.githubusercontent.com/leopardracer/ai-creator-agency/main/install.ps1 | iex
$ErrorActionPreference = "Stop"

$Repo = "https://github.com/leopardracer/ai-creator-agency.git"
$Dir = if ($env:AGENCY_DIR) { $env:AGENCY_DIR } else { Join-Path $HOME "ai-creator-agency" }

if (-not (Get-Command git -ErrorAction SilentlyContinue)) { throw "git is required" }
$Py = (Get-Command python -ErrorAction SilentlyContinue)
if (-not $Py) { throw "Python 3.11+ is required" }
& python -c "import sys; sys.exit(0 if sys.version_info >= (3, 11) else 1)"
if ($LASTEXITCODE -ne 0) { throw "Python 3.11+ is required" }

if (Test-Path (Join-Path $Dir ".git")) {
  git -C $Dir pull --ff-only
} else {
  git clone --depth 1 $Repo $Dir
}

& python -m pip install --user -e $Dir | Out-Null
Write-Host ""
Write-Host "Installed. Try:"
Write-Host "  agency math"
Write-Host "  agency init my-agency; cd my-agency; agency check"
