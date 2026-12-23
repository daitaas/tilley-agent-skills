# Stage the OpenAI ZIP without changing the source files or the packaged paths.
$ErrorActionPreference = 'Stop'
$repo = Split-Path $PSScriptRoot -Parent
$stage = Join-Path ([System.IO.Path]::GetTempPath()) ([guid]::NewGuid().ToString())
$out = Join-Path $repo 'tilley-openai-plugin.zip'

try {
    $skills = (New-Item -ItemType Directory (Join-Path $stage 'skills')).FullName
    Copy-Item (Join-Path $repo 'claude/skills/*'), (Join-Path $repo 'skills/*') $skills -Recurse
    Copy-Item (Join-Path $PSScriptRoot 'openai/plugin.json'), (Join-Path $PSScriptRoot 'openai/mcp.json') $stage
    Copy-Item (Join-Path $repo 'assets') $stage -Recurse

    $zip = Join-Path $stage 'tilley-openai-plugin.zip'
    tar -a -cf $zip -C $stage plugin.json mcp.json skills assets
    if ($LASTEXITCODE) { throw 'tar could not create the OpenAI plugin zip.' }
    $names = tar -tf $zip
    if ($LASTEXITCODE -or ($names -match '\\')) { throw 'Invalid OpenAI plugin zip entries.' }
    $manifest = Get-Content (Join-Path $stage 'plugin.json') -Raw | ConvertFrom-Json
    $metadata = $manifest.extensions.'com.openai'
    foreach ($path in 'plugin.json', 'mcp.json', $metadata.onboardingSkill, $metadata.interface.logo, $metadata.interface.composerIcon) {
        if ($path -and ($names -cnotcontains ($path -replace '^\./', ''))) { throw "Missing from zip: $path" }
    }

    Move-Item $zip $out -Force
    Write-Host "OpenAI plugin zip: $out (version $($manifest.version))"
}
finally {
    if (Test-Path $stage) { Remove-Item $stage -Recurse -Force }
}
