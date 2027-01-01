#requires -Version 7.2
param([string]$Out,[string]$Book,[string]$HB="$HOME/Humboldt/humboldt.exe",[switch]$Awake)
$ErrorActionPreference='Stop'
$src=(New-Item -ItemType Directory -Path "$Out/src" -Force).FullName
Copy-Item "$PSScriptRoot/../../source/*.txt" $src -Force
if(!$Awake){& "$PSScriptRoot/../asleep.ps1" -Source $src}
Copy-Item "$PSScriptRoot/treasure.txt" "$src/extra.txt" -Force
$helpers=(Get-Content -Raw "$src/playninth.txt").Split('fn main(')[0]
Set-Content -Path "$src/wakehelpers.txt" -Value $helpers -Encoding utf8NoBOM
function Invoke-Objects { & $HB @args; if($LASTEXITCODE){throw "Failed at $($args[1])"} }
$limits='--allow','functions','--memory','900000000','--steps','1800000000000'
Invoke-Objects run "$src/weave.txt" =extra --read "$src" --output "$Out/items.txt" @limits
Invoke-Objects make "$Out/items.txt" --output "$Out/items.hb"
foreach($mode in 'damage','saves','all','gifts'){
    Invoke-Objects run "$Out/items.hb" $Book "=$mode" @limits --output "$Out/$mode.csv"
    if($mode -eq 'saves'){
        $data=[IO.File]::ReadAllBytes("$Out/$mode.csv")
        if($data.Length -ne 172032){throw 'Save sizes'}
        $i=0
        foreach($name in 'Lantern','Glass','Crown'){
            [IO.File]::WriteAllBytes("$Out/$name.sav",$data[$i..($i+57343)])
            $i+=57344
        }
    }else{ Get-Content "$Out/$mode.csv" }
}
