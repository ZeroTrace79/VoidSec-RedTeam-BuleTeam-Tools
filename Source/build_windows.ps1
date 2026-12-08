$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath $PSScriptRoot
if (-not (Get-Command py -ErrorAction SilentlyContinue)) { throw 'Python 3 must be installed.' }
py -m pip install -r .\requirements-build.txt
$data = (Resolve-Path -LiteralPath .\Data).Path
$assets = (Resolve-Path -LiteralPath .\assets).Path
$fonts = (Resolve-Path -LiteralPath .\fonts).Path
py -m PyInstaller --noconfirm --clean --windowed `
  --name 'VoidSec Toolkit' `
  --icon (Join-Path $assets 'voidsec.ico') `
  --add-data "$data;Data" `
  --add-data "$(Join-Path $assets 'voidsec-tools-logo.png');assets" `
  --add-data "$(Join-Path $assets 'voidsec-tools-logo-ui.png');assets" `
  --add-data "$(Join-Path $assets 'voidsec.ico');assets" `
  --add-data "$fonts;fonts" `
  --distpath '.\dist' --workpath '.\.build' --specpath '.\.build' '.\voidsec_tools.py'
Write-Host 'EXE: .\dist\VoidSec Toolkit.exe'
