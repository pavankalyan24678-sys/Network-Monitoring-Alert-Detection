$ErrorActionPreference='Stop'
Set-Location $PSScriptRoot
python -m unittest discover -s tests -v
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
python monitor.py samples/interfaces.csv
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
Write-Host 'Local checks passed.'
