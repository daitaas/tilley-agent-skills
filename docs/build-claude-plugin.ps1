# Build tilley-claude-plugin.zip from origin/main.
# Zip root: the Claude Directory plugin from claude/.
# Does not upload. The S3 step is in docs/claude-plugin.md.
$ErrorActionPreference = 'Stop'
$repo = Split-Path $PSScriptRoot -Parent
Set-Location $repo
git fetch origin main
if ($LASTEXITCODE) { throw 'git fetch failed' }
$source = 'origin/main'
$sha = (git rev-parse $source).Trim()
$out = Join-Path $repo 'tilley-claude-plugin.zip'
git archive --format=zip -o $out "${source}:claude"
if ($LASTEXITCODE) { throw 'git archive failed' }
Write-Host "tilley-claude-plugin.zip $sha"
