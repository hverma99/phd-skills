#Requires -Version 5.1
<#
.SYNOPSIS
    Installs this repo's skills into ~/.claude/ (global claude directory).

.DESCRIPTION
    Copies skills\* from this repo into
    ~\.claude\skills
#>

$ErrorActionPreference = 'Stop'
$RepoRoot = $PSScriptRoot

$SourceSkills = Join-Path $RepoRoot 'skills'
$TargetSkills = Join-Path $HOME '.claude\skills'

Write-Host "phd-skills setup"
Write-Host "Repo root: $RepoRoot"
Write-Host ""

New-Item -ItemType Directory -Force -Path $TargetSkills | Out-Null

$items = Get-ChildItem -Path $SourceSkills
foreach ($item in $items) {
    Copy-Item -Path $item.FullName -Destination $TargetSkills -Recurse -Force
}

Write-Host "Installed skills: $($items.Count) item(s) -> $TargetSkills"
Write-Host ""
Write-Host "Done."
