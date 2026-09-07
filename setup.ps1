#Requires -Version 5.1
<#
.SYNOPSIS
    Installs this repo's skills, agents, and commands into ~/.claude/.

.DESCRIPTION
    Copies skills\*, agents\*, and commands\* from this repo into
    $HOME\.claude\skills, $HOME\.claude\agents, and $HOME\.claude\commands
    respectively, creating the target directories if needed.

#>

$ErrorActionPreference = 'Stop'

# Location-independent: resolve everything relative to this script's own
# directory rather than assuming a fixed install path.
$RepoRoot = $PSScriptRoot

$ClaudeHome = Join-Path $HOME '.claude'
$TargetSkills   = Join-Path $ClaudeHome 'skills'
$TargetAgents   = Join-Path $ClaudeHome 'agents'
$TargetCommands = Join-Path $ClaudeHome 'commands'

$SourceSkills   = Join-Path $RepoRoot 'skills'
$SourceAgents   = Join-Path $RepoRoot 'agents'
$SourceCommands = Join-Path $RepoRoot 'commands'

function Install-Component {
    param(
        [string]$Name,
        [string]$SourceDir,
        [string]$TargetDir
    )

    if (-not (Test-Path $SourceDir)) {
        Write-Host "Skipping $Name : source directory not found ($SourceDir)."
        return
    }

    New-Item -ItemType Directory -Force -Path $TargetDir | Out-Null

    $items = Get-ChildItem -Path $SourceDir
    foreach ($item in $items) {
        Copy-Item -Path $item.FullName -Destination $TargetDir -Recurse -Force
    }

    $count = (Get-ChildItem -Path $SourceDir).Count
    Write-Host "Installed $Name : $count item(s) -> $TargetDir"
}

Write-Host "phd-skills setup"
Write-Host "Repo root: $RepoRoot"
Write-Host ""

Install-Component -Name 'skills'   -SourceDir $SourceSkills   -TargetDir $TargetSkills
Install-Component -Name 'agents'   -SourceDir $SourceAgents   -TargetDir $TargetAgents
Install-Component -Name 'commands' -SourceDir $SourceCommands -TargetDir $TargetCommands

Write-Host ""
Write-Host "Done. Skills, agents, and commands are installed under $ClaudeHome."
