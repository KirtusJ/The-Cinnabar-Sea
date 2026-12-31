#requires -Version 7.2
# Host orchestration. All compiler, assembler and image steps run in Humboldt.
[CmdletBinding()]
param(
    [Parameter(Mandatory)][string]$Humboldt,
    [Parameter(Mandatory)][string]$Out
)
$ErrorActionPreference='Stop'
$homeHB=(Resolve-Path -LiteralPath $Humboldt).Path
$src=Join-Path $homeHB 'src'
$hb=if($IsWindows){Join-Path $homeHB 'humboldt.exe'}else{Join-Path $homeHB 'humboldt'}
$game=Split-Path $PSScriptRoot -Parent
if(Test-Path -LiteralPath $Out){throw 'Use a new output folder.'}
$dest=(New-Item -ItemType Directory -Path $Out).FullName
$set=(New-Item -ItemType Directory -Path "$dest/src").FullName
$play=(New-Item -ItemType Directory -Path "$dest/Play").FullName
$limits=@('--memory','1000000000','--steps','15000000000')
function Invoke-Cinnabar {
    & $hb @args
    if($LASTEXITCODE){throw "Humboldt failed at $($args[1])"}
}
function Test-SeaInput([string]$file,[string]$expected) {
    if((Get-FileHash -LiteralPath $file).Hash -ne $expected){throw "Unexpected input $file"}
}
$before=@($env:TEMP,$env:TMP,$env:TMPDIR)
Push-Location $game
try{
    $env:TEMP=$dest
    $env:TMP=$dest
    $env:TMPDIR=$dest
    Test-SeaInput "$src/gate.s" '7F932513FFDD78EBF8F6153133AD4F80AD95EA218355C58FD45D1FEA8730A668'
    Test-SeaInput "$src/windows.s" '1FFC7379C249744D7E7DA3794483CEF7F6396B5B20CCFC47692BE9FAD198B0A1'
    Test-SeaInput "$src/as.hb" '1CD14CB9C2166B49E47ADDF79F508DB78C057DCD070F6E176B0FAFA223F8FF1B'
    Test-SeaInput 'art/render.table' '4CB7376A65EC59D7F7556856666AFD46911707BC76006E4B54136BFDC6C1472C'
    Invoke-Cinnabar run source/glaze.txt --output "$dest/dyes" @limits
    Invoke-Cinnabar run source/atlas.txt art/earth.hg art/cities.hg art/pandas.hg "$dest/dyes" --read art --output "$dest/models" @limits
    Invoke-Cinnabar run source/library.txt catalog/basin.txt catalog/spine.txt catalog/tide.txt catalog/accounts.txt --read catalog --output "$dest/book"
    Invoke-Cinnabar run source/bundle.txt "$dest/models" art/compass.bin art/letters.pack "$dest/book" --output "$dest/game.pack" @limits
    Test-SeaInput "$dest/game.pack" 'C403B3740431A18CDB4668CF0E236DEBE4BC8F7EBC48EE1794CC0FE431B8AA7A'
    Copy-Item source/*.txt $set
    Copy-Item windows/native.txt,windows/checkwin.txt,windows/window.txt,windows/deskwords.txt $set -Force
    Invoke-Cinnabar run source/weave.txt =native --read $set --output "$dest/app.txt"
    Invoke-Cinnabar make "$dest/app.txt" --output "$dest/app.hb"
    Invoke-Cinnabar code "$dest/app.hb" "$dest/app.eh"
    $ok=Invoke-Cinnabar run "$src/eh02.hb" "$dest/app.eh"
    if($ok -ne '1'){throw 'Emperor refused the application'}
    Invoke-Cinnabar run engine/archive.txt "$dest/app.eh" "$dest/app.hb" "$dest/game.pack" --read art --allow programs --output "$dest/app.arc" @limits
    Invoke-Cinnabar run windows/icons.txt art/signet.bgra --output "$dest/icons"
    Invoke-Cinnabar run windows/prep.txt "$src/gate.s" =gate --output "$dest/gate.s"
    Invoke-Cinnabar run windows/prep.txt "$src/windows.s" =windows --output "$dest/windows.s"
    Invoke-Cinnabar run windows/bindings.txt windows/calls.map =windows --output "$dest/bindings.s"
    Copy-Item windows/pe.ld $dest
    Copy-Item fonts/*OFL.txt $play
    Copy-Item windows/README.md $play
    Set-Location $dest
    Invoke-Cinnabar run "$src/as.hb" =gate.s =pe.ld =WINDOWS =.text --read . --output gate.bin @limits
    Invoke-Cinnabar run "$src/as.hb" =gate.s =pe.ld =WINDOWS =.imports --read . --output gate.imports @limits
    $name='The Cinnabar Sea.exe'
    $exe=Join-Path $play $name
    Invoke-Cinnabar run "$game/windows/pe.txt" app.arc gate.bin gate.imports icons --output $exe @limits
    $hash=(Get-FileHash -LiteralPath $exe).Hash
    [IO.File]::WriteAllText("$play/SHA256SUMS.txt","$hash  $name`n")
    Write-Host "$exe  $hash"
}finally{
    Pop-Location
    $env:TEMP,$env:TMP,$env:TMPDIR=$before
}
