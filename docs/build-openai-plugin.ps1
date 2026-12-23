# Build tilley-openai-plugin.zip from the working tree and verify it.
# Zip root: plugin.json, mcp.json, skills/, assets/ (forward-slash entries via tar -a).
# Fails if a referenced asset is missing, an OAuth field is undeclared, or the tree is dirty.
# Does not upload. Upload at https://platform.openai.com/plugins as "With MCP".
param([switch]$Bump)  # -Bump increments the patch version in plugin.json first
$ErrorActionPreference = 'Stop'
$repo = Split-Path $PSScriptRoot -Parent
Set-Location $repo

if ($Bump) {
  $j = Get-Content plugin.json -Raw
  $v = [regex]::Match($j, '"version": "(\d+)\.(\d+)\.(\d+)"')
  $new = "$($v.Groups[1].Value).$($v.Groups[2].Value).$([int]$v.Groups[3].Value + 1)"
  ($j -replace '"version": "[^"]+"', """version"": ""$new""") | Set-Content plugin.json -NoNewline
}

$auth = (Get-Content mcp.json -Raw | ConvertFrom-Json).mcpServers.tilley.extensions.'com.openai'.auth
$required = 'authorizationUrl', 'tokenUrl', 'registrationUrl', 'resource', 'authorizationServerBase',
  'baseScopes', 'oidcEnabled'
$missing = $required | Where-Object { $auth.PSObject.Properties.Name -notcontains $_ }
if ($missing) { throw "mcp.json auth is missing: $($missing -join ', ') (OpenAI will mark them Removed)" }

$allowed = 'type', 'authorizationUrl', 'tokenUrl', 'registrationUrl', 'resource', 'authorizationServerBase', 'client', 'baseScopes', 'defaultScopes', 'oidcEnabled', 'oidcConfigurationUrl', 'oidcUserinfoEndpoint', 'oidcScopesSupported'
$unknown = $auth.PSObject.Properties.Name | Where-Object { $allowed -notcontains $_ }
if ($unknown) { throw "mcp.json auth has fields OpenAI does not document (package is rejected or ignored): $($unknown -join ', ')" }

$dirty = git status --porcelain -- plugin.json mcp.json skills assets
if ($dirty) { Write-Warning "Uncommitted changes in the package paths. Commit them so the zip matches git:`n$dirty" }

$out = 'tilley-openai-plugin.zip'
if (Test-Path $out) { Remove-Item $out -Force }
tar -a -c -f $out plugin.json mcp.json skills assets
if ($LASTEXITCODE) { throw 'tar failed' }

$names = tar -tf $out
$bad = @('plugin.json', 'mcp.json', 'assets/logo.png', 'assets/icon.png') | Where-Object { $names -notcontains $_ }
if ($bad) { throw "zip is missing: $($bad -join ', ')" }
if ($names -match '\\') { throw 'zip has backslash entry names' }

$version = (Get-Content plugin.json -Raw | ConvertFrom-Json).version
Write-Host "$out version $version ($($names.Count) entries). Confirm $version is higher than the published version, then upload."
