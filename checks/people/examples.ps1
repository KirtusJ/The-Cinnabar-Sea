# After running check.ps1 against the matching source and book
[CmdletBinding()]
param(
    [string]$Humboldt="$HOME/Humboldt/humboldt.exe",
    [string]$Out="$PSScriptRoot/trial",
    [string]$Book="$Out/book"
)
$ErrorActionPreference='Stop'
if(Test-Path -LiteralPath "$Out/examples") {throw 'Use a trial without an existing examples directory'}
$dest=(New-Item -ItemType Directory -Force -Path "$Out/examples").FullName
foreach($test in 'plain','dispatch','ripe'){
    $name=@{plain='ordinary';dispatch='keepsake';ripe='ready'}[$test]
    $save="$dest/Tao-720-$name.sav"
    & $Humboldt run "$Out/tabletest.hb" "$Book" "=$test" --allow functions --memory 900000000 --steps 120000000000 --output "$save"
    if($LASTEXITCODE -or (Get-Item -LiteralPath $save).Length -ne 57344){ throw "Could not write $name" }
    Write-Host $save (Get-FileHash -LiteralPath $save).Hash
}
$binary="$Out/twin-pairs.bin"
& $Humboldt run "$Out/tabletest.hb" "$Book" =ledgers --allow functions --memory 900000000 --steps 120000000000 --output "$binary"
if($LASTEXITCODE -or (Get-Item -LiteralPath $binary).Length -ne 11*57344){throw "Twin Rafts ledger count"}
$stream=[IO.BinaryReader]::new([IO.File]::OpenRead((Resolve-Path -LiteralPath $binary).Path))
try{
    [IO.File]::WriteAllBytes("$dest/Tao-881-ready.sav",$stream.ReadBytes(57344))
    foreach($branch in 'ordinary','keepsake'){
        $names=@('881-letter','882-receipt','882-expedition','883-home','883-end')
        foreach($stage in $names) {
            $path="$dest/Tao-$stage-$branch.sav"
            [IO.File]::WriteAllBytes($path,$stream.ReadBytes(57344))
        }
    }
} finally {$stream.Dispose()}
Write-Host 'PASS paired postal, military and ending ledgers'
