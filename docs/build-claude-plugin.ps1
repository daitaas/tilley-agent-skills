# Build tilley-claude-plugin.zip from origin/main.
# Zip root: .claude-plugin/, .mcp.json, README.md, skills/
# Does not upload. The S3 step is in docs/claude-plugin.md.
$ErrorActionPreference = 'Stop'
$repo = Split-Path $PSScriptRoot -Parent
Set-Location $repo
git fetch origin main
$sha = (git rev-parse origin/main).Trim()
$out = Join-Path $repo 'tilley-claude-plugin.zip'
if (Test-Path $out) { Remove-Item $out -Force }
git archive --format=zip -o $out origin/main .claude-plugin .mcp.json README.md skills
Write-Host "tilley-claude-plugin.zip $sha"
