#requires -Version 7.2
[CmdletBinding()]
param(
    [string]$Humboldt="$HOME/Humboldt/humboldt.exe",
    [string]$Game="$PSScriptRoot/../..",
    [string]$Out="$PSScriptRoot/hearings",
    [switch]$Awake
)
$ErrorActionPreference='Stop'
if(Test-Path -LiteralPath $Out){throw 'Use a new folder for the hearing records.'}
$src=(New-Item -ItemType Directory -Path "$Out/src" -Force).FullName
Copy-Item "$Game/source/*.txt" $src
if(!$Awake){& "$PSScriptRoot/../asleep.ps1" -Source $src}
Copy-Item "$PSScriptRoot/hearingcontrol.txt","$PSScriptRoot/playseal.txt" $src
$limits=@('--allow','functions','--memory','900000000','--steps','1800000000000')
function Invoke-HearingCheck {
    & $Humboldt @args
    if($LASTEXITCODE){throw "Humboldt $($args[0]) failed"}
}
$Book="$Out/book"
Invoke-HearingCheck run "$src/library.txt" "$Game/catalog/basin.txt" "$Game/catalog/spine.txt" "$Game/catalog/tide.txt" "$Game/catalog/accounts.txt" --read "$Game/catalog" --output "$Book"
Invoke-HearingCheck run "$src/weave.txt" =playseal --read "$src" --output "$Out/playseal.txt" @limits
Invoke-HearingCheck run "$Out/playseal.txt" "$Book" "$PSScriptRoot/legacy.dat" =production @limits
foreach ($name in 'playbelow','hearingcontrol','playhearing') {
    Invoke-HearingCheck run "$src/weave.txt" "=$name" --read "$src" --output "$Out/$name.txt" @limits
    Invoke-HearingCheck make "$Out/$name.txt" --output "$Out/$name.hb"
}
Invoke-HearingCheck run "$Out/playhearing.hb" "$Book" =letters @limits
Invoke-HearingCheck run "$Out/playhearing.hb" "$Book" =archive @limits --output "$Out/archive.sav"
Invoke-HearingCheck run "$Out/playbelow.hb" "$Book" @limits --output "$Out/grand-tour.txt"
Invoke-HearingCheck run "$Out/hearingcontrol.hb" "$Book" @limits --output "$Out/control.txt"
foreach ($mode in 'votes','opposed') {
    Invoke-HearingCheck run "$Out/playhearing.hb" "$Book" "=$mode" @limits --output "$Out/$mode.csv"
    $records = Import-Csv -LiteralPath "$Out/$mode.csv"
    $matches = @($records | Where-Object { $_.pledge -eq $_.law }).Count
    if($records.Count -ne 180 -or (($mode -eq 'votes') -and $matches -ne 180) -or (($mode -eq 'opposed') -and $matches -ne 0)){throw "Unexpected $mode count"}
    if (!$Awake -and (Compare-Object (Get-Content "$Out/$mode.csv") (Get-Content "$PSScriptRoot/$mode.csv") -SyncWindow 0)) {throw "Different $mode tally"}
    Write-Host "PASS $mode reproduced 180 hearings with $matches successful pledges"
}
