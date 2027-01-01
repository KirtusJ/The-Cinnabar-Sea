#requires -Version 7.2
param(
    [string]$Game=(Get-Location).Path,
    [string]$Humboldt="$HOME/Humboldt/humboldt.exe",
    [string]$Book,
    [string]$Out="$PSScriptRoot/trial",
    [switch]$Refresh,
    [switch]$Awake,
    [string[]]$Modes=@("counter","journeys","roll","exile","risk","wake","cohort")
)
$ErrorActionPreference='Stop'
if ((Test-Path -LiteralPath $Out) -and !$Refresh){throw "Supply a new output folder."}
$Game=(Resolve-Path $Game).Path
$src=(New-Item -ItemType Directory -Path "$Out/src" -Force).FullName
Copy-Item "$Game/source/*.txt" $src -Force
if(!$Awake){& "$PSScriptRoot/../asleep.ps1" -Source $src}
Copy-Item -LiteralPath "$PSScriptRoot/sundries.txt" -Destination $src -Force
function Invoke-Satchel {
    & $Humboldt @args
    if ($LASTEXITCODE) {throw "Build or test failed at $($args[1])"}
}
if(!$Book) {
    $Book="$Out/book"
    Invoke-Satchel run "$Game/source/library.txt" "$Game/catalog/basin.txt" "$Game/catalog/spine.txt" "$Game/catalog/tide.txt" "$Game/catalog/accounts.txt" --read "$Game/catalog" --output "$Book"
}
$limits=@('--allow','functions','--memory','900000000','--steps','1800000000000')
Invoke-Satchel run "$src/weave.txt" =sundries --read $src --output "$Out/sundries.txt" @limits
Invoke-Satchel make "$Out/sundries.txt" --output "$Out/sundries.hb"
foreach($item in $Modes) {
    Invoke-Satchel run "$Out/sundries.hb" "$Book" "=$item" @limits --output "$Out/$item.csv"
    $rows=@(Import-Csv "$Out/$item.csv")
    Write-Host "$item $($rows.Count) observations"
}
