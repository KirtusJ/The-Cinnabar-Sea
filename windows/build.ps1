#requires -Version 7.2
# Host orchestration. All compiler, assembler and image steps run in Humboldt.
[CmdletBinding()]
param(
    [Parameter(Mandatory)][string]$Humboldt,
    [Parameter(Mandatory)][string]$Out,
    [ValidateSet('play','table','mouth','post','fall','ash')][string]$Suite='play',
    [ValidatePattern('^[0-9a-fA-F]{64}$')]
    [string]$GamePackHash='6DFC9F56269757C27F72DE20DF4C04E99312D8BDD381592BDF0341D2C8334763'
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
    $actual=(Get-FileHash -LiteralPath $file).Hash
    if($actual -ne $expected){throw "Unexpected input $file, SHA256 $actual (expected $expected)"}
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
    Test-SeaInput "$dest/game.pack" $GamePackHash
    Copy-Item source/*.txt $set
    Copy-Item windows/native.txt,windows/checkwin.txt,windows/window.txt,windows/deskwords.txt $set -Force
    Copy-Item windows/relay.txt,engine/fallgate.txt $set -Force
    Copy-Item "windows/${Suite}proof.txt" "$set/proof.txt"
    # Build the static desktop game with the extended size profile. The same woven source
    # supplies both the text lookup indices and the read-only bank payload.
    Invoke-Cinnabar run source/weave.txt =native --read $set --output "$dest/woven.txt" @limits
    Invoke-Cinnabar run source/pressbanks.txt "$dest/woven.txt" =source --output "$dest/pressed.txt" @limits
    # The busiest functions go first: HB03 calls those in fewer bytes.
    Invoke-Cinnabar run source/busiest.txt "$dest/pressed.txt" --output "$dest/app.txt" @limits
    & "$game/engine/ashbuild.ps1" -Humboldt $homeHB -Out $dest
    # The second program: 256 KiB of its own, started by the game through its gate.
    Invoke-Cinnabar run source/weave.txt =fall --read source --output "$dest/fall.woven" @limits
    Invoke-Cinnabar run source/busiest.txt "$dest/fall.woven" --output "$dest/fall.txt" @limits
    Invoke-Cinnabar make "$dest/fall.txt" --output "$dest/fall.hb"
    Invoke-Cinnabar code "$dest/fall.hb" "$dest/fall.eh"
    $ok=Invoke-Cinnabar run "$src/eh02.hb" "$dest/fall.eh"
    if($ok -ne '1'){throw 'Emperor refused the second program'}
    Invoke-Cinnabar run engine/pair.txt "$dest/fall.eh" "$dest/fall.hb" --output "$dest/fall.pair"
    Invoke-Cinnabar run engine/archive.txt "$dest/app.eh" "$dest/app.hb" "$dest/game.pack" "$dest/fall.pair" --read art --allow programs --output "$dest/base.arc" @limits
    Invoke-Cinnabar run source/pressbanks.txt "$dest/woven.txt" "$dest/base.arc" --output "$dest/app.arc" @limits
    Invoke-Cinnabar run windows/icons.txt art/signet.bgra --output "$dest/icons"
    Invoke-Cinnabar run windows/prep.txt "$src/gate.s" =gate --output "$dest/gate.s"
    Invoke-Cinnabar run windows/prep.txt "$src/windows.s" =windows --output "$dest/windows.s"
    Invoke-Cinnabar run windows/bindings.txt windows/calls.map =windows --output "$dest/bindings.s"
    Copy-Item windows/pe.ld $dest
    Copy-Item fonts/*OFL.txt $play
    $licenses=New-Item -ItemType Directory -Path "$play/fonts"
    Copy-Item fonts/*OFL.txt $licenses.FullName
    Copy-Item notices "$play/notices" -Recurse
    Copy-Item 'docs/ash/The-Sixth-Seal.html' "$play/The Sixth Seal.html"
    # Never beside the program: these carry the names of a player's own three slots.
    Expand-Archive -LiteralPath 'docs/ash/Three-Ledgers.zip' -DestinationPath "$play/Examples/The Ash Interregnum"
    Expand-Archive -LiteralPath 'docs/falls/Three-Winters.zip' -DestinationPath "$play/Examples/The Water Sits Down"
    Copy-Item PLAY.md $play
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
