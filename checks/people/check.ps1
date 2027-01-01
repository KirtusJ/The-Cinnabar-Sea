#requires -Version 7.2
[CmdletBinding()]
param(
    [string]$Game=(Get-Location).Path,
    [string]$Humboldt="$HOME/Humboldt/humboldt.exe",
    [string]$Book,
    [string]$Out="$PSScriptRoot/trial",
    [switch]$Awake,
    [ValidateSet('landing','scan','choices','damaged','end','campaign','all')]
    [string]$Mode='all'
)
$ErrorActionPreference='Stop'
if(Test-Path -LiteralPath $Out) {throw 'Use a new trial directory'}
$Game=(Resolve-Path -LiteralPath $Game).Path
$dest=(New-Item -ItemType Directory -Force -Path "$Out/src").FullName
Copy-Item "$Game/source/*.txt" $dest -Force
if(!$Awake){& "$PSScriptRoot/../asleep.ps1" -Source $dest}
Copy-Item -LiteralPath "$PSScriptRoot/tabletest.txt" -Destination $dest -Force
function Invoke-Table {
    & $Humboldt @args
    if($LASTEXITCODE) {throw "Humboldt stopped at $($args[1])"}
}
if(!$Book) {
    $Book="$Out/book"
    Invoke-Table run "$Game/source/library.txt" "$Game/catalog/basin.txt" "$Game/catalog/spine.txt" "$Game/catalog/tide.txt" "$Game/catalog/accounts.txt" --read "$Game/catalog" --output "$Book"
}
$limits=@('--allow','functions','--memory','900000000','--steps','120000000000')
Invoke-Table run "$dest/weave.txt" =tabletest --read "$dest" --output "$Out/tabletest.txt" @limits
Invoke-Table make "$Out/tabletest.txt" --output "$Out/tabletest.hb"
$selected=@($Mode)
if($Mode -eq 'all') {$selected=@('choices','damaged','end','campaign','landing')}
foreach($test in $selected){
    Invoke-Table run "$Out/tabletest.hb" "$Book" "=$test" @limits --output "$Out/$test.csv"
    $rows=@(Import-Csv -LiteralPath "$Out/$test.csv")
    $expected=@{choices=96;damaged=32;end=6;campaign=12;landing=12}
    if($test -ne 'scan' -and $rows.Length -ne $expected[$test]){ throw "Wrong count in $test" }
    if($test -eq 'damaged') {
        foreach($record in $rows) {
            if($record.reloaded -ne '0' -or $record.household_accepted -ne '0' -or $record.whole_accepted -ne '0') {throw "Accepted damaged record at $($record.offset)"}
        }
    }
    Write-Host "PASS $test $($rows.Length) records"
}
