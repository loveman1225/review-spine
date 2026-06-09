param(
    [string]$Destination
)

$ErrorActionPreference = "Stop"

if (-not $Destination) {
    if ($env:CODEX_HOME) {
        $Destination = Join-Path $env:CODEX_HOME "skills"
    } else {
        $Destination = Join-Path $env:USERPROFILE ".codex\skills"
    }
}

$root = Split-Path -Parent $MyInvocation.MyCommand.Path
New-Item -ItemType Directory -Force -Path $Destination | Out-Null

Get-ChildItem -LiteralPath $root -Directory -Filter "review-spine*" | ForEach-Object {
    $target = Join-Path $Destination $_.Name
    if (Test-Path $target) {
        Remove-Item -LiteralPath $target -Recurse -Force
    }
    Copy-Item -LiteralPath $_.FullName -Destination $target -Recurse
    Write-Output "Installed $($_.Name) -> $target"
}

Write-Output "Done. Restart Codex or reload skills if needed."
