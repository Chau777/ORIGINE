$ErrorActionPreference = "Stop"
py -3 -m venv .venv
& .\.venv\Scripts\python.exe -m pip install --upgrade pip
& .\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
if (-not (Test-Path .env)) {
    Copy-Item .env.example .env
    Write-Host "Created .env. Edit it and set a private ORIGINE_BRIDGE_TOKEN before starting."
}
