#requires -Version 7.2
[CmdletBinding()]
param(
    [Parameter(Mandatory)][string]$GameExe,
    [Parameter(Mandatory)][string]$WiX,
    [Parameter(Mandatory)][string]$Out,
    [switch]$UpgradeFixture
)
# Package the released 1.3.0 payload. Never harvest a player's folder.
$ErrorActionPreference='Stop'
$hash='C9AF926B00AFAE6AD11EDC39401CDF679F8FEA44CDD0EFC731185759FFC9EBC4'
$game=(Resolve-Path -LiteralPath $GameExe).Path
if((Get-FileHash -LiteralPath $game).Hash -ne $hash){throw 'Expected the released Windows x64 v1.3.0 executable'}
$tools=(Resolve-Path -LiteralPath $WiX).Path
foreach($name in 'candle.exe','light.exe','WixUIExtension.dll'){
    if(!(Test-Path -LiteralPath "$tools/$name" -PathType Leaf)){throw "WiX 3.14.1 tool missing: $name"}
}
if(Test-Path -LiteralPath $Out){throw 'Choose a new output folder'}
$repo=(Resolve-Path -LiteralPath "$PSScriptRoot/../..").Path
$dest=(New-Item -ItemType Directory -Path $Out).FullName
$work=(New-Item -ItemType Directory -Path "$dest/work").FullName
$version='1.3.0'
$code='1941EEF3-FE02-436E-87B3-5FCF9661B39C'
$file='The-Cinnabar-Sea-windows-x64.msi'
if($UpgradeFixture){
    # Lower test version with identical payload for a disposable account.
    $version='1.2.999'
    $code='CD8D85A9-2EED-4FF9-8F1C-10A0017EE29B'
    $file='UpgradeFixture.msi'
}
$before=$env:TEMP,$env:TMP
try{
    $env:TEMP=$work
    $env:TMP=$work
    . "$PSScriptRoot/Artwork.ps1"
    New-CourtArtwork "$repo/art/signet.bgra" $work
    [IO.File]::WriteAllText("$work/SHA256SUMS.txt","$hash  The Cinnabar Sea.exe`n")
    & "$tools/candle.exe" -nologo -arch x64 "-dRepo=$repo" "-dWork=$work" "-dGameExe=$game" `
        "-dVersion=$version" "-dProductCode=$code" -out "$work/Game.wixobj" "$PSScriptRoot/Cinnabar.wxs"
    if($LASTEXITCODE){throw 'WiX compilation failed'}
    & "$tools/light.exe" -nologo -ext "$tools/WixUIExtension.dll" -cultures:en-us `
        -loc "$PSScriptRoot/English.wxl" -pdbout "$work/Game.wixpdb" -out "$dest/$file" "$work/Game.wixobj"
    if($LASTEXITCODE){throw 'WiX linking or validation failed'}
    $sum=(Get-FileHash -LiteralPath "$dest/$file").Hash.ToLowerInvariant()
    [IO.File]::WriteAllText("$dest/$file.sha256","$sum  $file`n")
    Write-Host "$sum  $file"
}finally{$env:TEMP,$env:TMP=$before}
