<#
.SYNOPSIS
PowerShell runner for standalone skill repository pro-reading-information-diet-curator.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/pro-reading-information-diet-curator'
)

$ErrorActionPreference = 'Stop'
$SkillId = '497'
$SkillSlug = 'pro-reading-information-diet-curator'
$RepoUrl = 'https://github.com/vbc-official/pro-reading-information-diet-curator.git'

$RequiredInputs = @(
    @{ Field = 'Learning Goals & Topics'; Detail = '2-4 core domains to stay sharp in (e.g., AI engineering, leadership, history, personal finance).' },
    @{ Field = 'Current Time Leaks'; Detail = 'Apps/sites where doomscrolling happens and typical trigger times (morning in bed, lunch, late night).' },
    @{ Field = 'Available Reading Time'; Detail = 'Realistic daily/weekly minutes for books, articles, and podcasts.' },
    @{ Field = 'Preferred Tools'; Detail = 'E-reader, physical books, Readwise Reader/Pocket/Instapaper, RSS reader, or note app.' }
)
$Checklist = @(
    '3-Tier Information Diet blueprint tailored to learning goals.',
    'Anti-Doomscroll phone & browser friction checklist.',
    'Daily 20-minute reading ritual & Read-It-Later triage workflow.',
    '3-Bullet Book/Article synthesis note template.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Curating a High-Signal Information Diet and Anti-Doomscroll Routine'
            Category = 'Career, Productivity & Creator'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
