#requires -Version 7.2
[CmdletBinding()]
param(
    [string]$Game="$PSScriptRoot/../..",
    [string]$Humboldt="$HOME/Humboldt/humboldt.exe",
    [string]$Book,
    [int]$First=3105,
    [int]$Count=45,
    [switch]$Snapshots,
    [string]$Out="$PSScriptRoot/trial",
    [switch]$Awake
)
$ErrorActionPreference='Stop'
if($First -lt 1 -or $Count -lt 1){throw 'Positive seed range required'}
if(Test-Path -LiteralPath $Out){throw 'Use a fresh output folder.'}
$src=(New-Item -ItemType Directory -Path "$Out/src" -Force).FullName
Copy-Item "$Game/source/*.txt" $src
if(!$Awake){& "$PSScriptRoot/../asleep.ps1" -Source $src}
foreach($name in 'pressure','branch','veto','market','malformed','network'){
    Copy-Item -LiteralPath "$PSScriptRoot/$name.txt" -Destination "$src/$name.txt"
}
$limits=@('--allow','functions','--memory','900000000','--steps','1800000000000')
function Invoke-PressureTest {
    & $Humboldt @args
    if($LASTEXITCODE){throw "Humboldt $($args[0]) failed"}
}
if(!$Book) {
    $Book="$Out/book"
    Invoke-PressureTest run "$src/library.txt" "$Game/catalog/basin.txt" "$Game/catalog/spine.txt" "$Game/catalog/tide.txt" "$Game/catalog/accounts.txt" --read "$Game/catalog" --output "$Book"
}
foreach($name in 'veto','branch','market','malformed'){
    Invoke-PressureTest run "$src/weave.txt" "=$name" --read "$src" --output "$Out/$name.txt" @limits
    Invoke-PressureTest run "$Out/$name.txt" "$Book" @limits --output "$Out/$name.csv"
}
Invoke-PressureTest run "$src/weave.txt" =network --read "$src" --output "$Out/network.txt" @limits
Invoke-PressureTest run "$Out/network.txt" "$Book" @limits --output "$Out/routes.txt"
Invoke-PressureTest run "$src/weave.txt" =pressure --read "$src" --output "$Out/pressure.txt" @limits
Invoke-PressureTest make "$Out/pressure.txt" --output "$Out/pressure.hb"
Invoke-PressureTest run "$Out/pressure.hb" "$Book" =events @limits --output "$Out/events.csv"
if($Snapshots){
    $snap=(New-Item -ItemType Directory -Path "$Out/snapshots").FullName
    Invoke-PressureTest run "$Out/pressure.hb" "$Book" =saves @limits --output "$Out/steps.bin"
    $stream=[IO.BinaryReader]::new([IO.File]::OpenRead((Resolve-Path -LiteralPath "$Out/steps.bin").Path))
    try{
        if($stream.BaseStream.Length -ne (57344*108)){throw 'Snapshot count'}
        foreach($row in @(@('Yun',684),@('Tao',715),@('Hei',726))){
            foreach($branch in 'control','action'){
                $prefix="$snap/$($row[0])-$branch"
                [IO.File]::WriteAllBytes("$prefix-00-start.sav",$stream.ReadBytes(57344))
                foreach($t in 0..10){
                    $year=$row[1]+$t
                    if($t -lt 6){[IO.File]::WriteAllBytes("$prefix-$year-ready.sav",$stream.ReadBytes(57344))}
                    [IO.File]::WriteAllBytes("$prefix-$year-close.sav",$stream.ReadBytes(57344))
                }
            }
        }
    }finally{$stream.Dispose()}
}
Invoke-PressureTest run "$Out/pressure.hb" "$Book" =cohort "=$First" "=$Count" @limits --output "$Out/results.csv"
Get-FileHash "$Out/pressure.hb","$Out/results.csv","$Out/events.csv","$Out/branch.csv","$Out/veto.csv","$Out/market.csv","$Out/malformed.csv" | Format-Table -AutoSize
