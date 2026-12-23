# Build the OpenAI ZIP from the shared skill sources. Does not upload.
param([switch]$Bump)

$ErrorActionPreference = 'Stop'
$repo = Split-Path $PSScriptRoot -Parent
$pluginPath = Join-Path $PSScriptRoot 'openai/plugin.json'
$mcpPath = Join-Path $PSScriptRoot 'openai/mcp.json'

$auth = (Get-Content $mcpPath -Raw -Encoding UTF8 | ConvertFrom-Json).mcpServers.tilley.extensions.'com.openai'.auth
$required = 'authorizationUrl', 'tokenUrl', 'registrationUrl', 'resource', 'authorizationServerBase',
    'baseScopes', 'oidcEnabled'
$missing = $required | Where-Object { $auth.PSObject.Properties.Name -notcontains $_ }
if ($missing) { throw "mcp.json auth is missing: $($missing -join ', ') (OpenAI will mark them Removed)" }

$allowed = 'type', 'authorizationUrl', 'tokenUrl', 'registrationUrl', 'resource', 'authorizationServerBase',
    'client', 'baseScopes', 'defaultScopes', 'oidcEnabled', 'oidcConfigurationUrl', 'oidcUserinfoEndpoint', 'oidcScopesSupported'
$unknown = $auth.PSObject.Properties.Name | Where-Object { $allowed -notcontains $_ }
if ($unknown) { throw "mcp.json auth has fields OpenAI does not document: $($unknown -join ', ')" }

if ($Bump) {
    $json = Get-Content $pluginPath -Raw -Encoding UTF8
    $versionField = [regex] '"version":\s*"(\d+)\.(\d+)\.(\d+)"'
    $v = $versionField.Match($json)
    if (-not $v.Success) { throw 'plugin.json must have a major.minor.patch version.' }
    $new = "$($v.Groups[1].Value).$($v.Groups[2].Value).$([int]$v.Groups[3].Value + 1)"
    [System.IO.File]::WriteAllText($pluginPath, $versionField.Replace($json, """version"": ""$new""", 1))
}

$dirty = git -C $repo status --porcelain -- docs/openai skills claude/skills assets
if ($dirty) { Write-Warning "Uncommitted ZIP inputs. Commit them so the ZIP matches git:`n$($dirty -join "`n")" }

$stage = Join-Path ([System.IO.Path]::GetTempPath()) ([guid]::NewGuid().ToString())
$out = Join-Path $repo 'tilley-openai-plugin.zip'

try {
    $skills = (New-Item -ItemType Directory (Join-Path $stage 'skills')).FullName
    Copy-Item (Join-Path $repo 'claude/skills/*'), (Join-Path $repo 'skills/*') $skills -Recurse
    Copy-Item $pluginPath, $mcpPath $stage
    Copy-Item (Join-Path $repo 'assets') $stage -Recurse

    $zip = Join-Path $stage 'tilley-openai-plugin.zip'
    tar -a -cf $zip -C $stage plugin.json mcp.json skills assets
    if ($LASTEXITCODE) { throw 'tar could not create the OpenAI plugin zip.' }
    $names = tar -tf $zip
    if ($LASTEXITCODE -or ($names -match '\\')) { throw 'Invalid OpenAI plugin zip entries.' }
    $manifest = Get-Content (Join-Path $stage 'plugin.json') -Raw -Encoding UTF8 | ConvertFrom-Json
    $metadata = $manifest.extensions.'com.openai'
    foreach ($path in 'plugin.json', 'mcp.json', 'assets/logo.png', 'assets/icon.png', $metadata.onboardingSkill, $metadata.interface.logo, $metadata.interface.composerIcon) {
        if ($path -and ($names -cnotcontains ($path -replace '^\./', ''))) { throw "Missing from zip: $path" }
    }

    Move-Item $zip $out -Force
    Write-Host "OpenAI plugin ZIP: $out (version $($manifest.version)). Confirm it is newer than the published version before uploading."
}
finally {
    if (Test-Path $stage) { Remove-Item $stage -Recurse -Force }
}
