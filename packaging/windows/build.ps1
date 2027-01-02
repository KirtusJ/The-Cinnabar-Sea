#requires -Version 7.2
[CmdletBinding()]
param(
    [Parameter(Mandatory)][string]$GameExe,
    [Parameter(Mandatory)][string]$WiX,
    [Parameter(Mandatory)][string]$Out,
    [switch]$UpgradeFixture
)
# Package the released 1.5.0 payload. Never harvest a player's folder.
$ErrorActionPreference='Stop'
$hash='E448E127460FC3A2612182D727086A162CC5E6F63B734C29870ECD01A720A5EC'
$game=(Resolve-Path -LiteralPath $GameExe).Path
if((Get-FileHash -LiteralPath $game).Hash -ne $hash){throw 'Expected the released Windows x64 v1.5.0 executable'}
$tools=(Resolve-Path -LiteralPath $WiX).Path
foreach($name in 'candle.exe','light.exe','WixUIExtension.dll'){
    if(!(Test-Path -LiteralPath "$tools/$name" -PathType Leaf)){throw "WiX 3.14.1 tool missing: $name"}
}
if(Test-Path -LiteralPath $Out){throw 'Choose a new output folder'}
$repo=(Resolve-Path -LiteralPath "$PSScriptRoot/../..").Path
$dest=(New-Item -ItemType Directory -Path $Out).FullName
$work=(New-Item -ItemType Directory -Path "$dest/work").FullName
$version='1.5.0'
$code='C6B36209-9704-4D4E-81CC-D93A79E42893'
$file='The-Cinnabar-Sea-windows-x64.msi'
if($UpgradeFixture){
    # Lower test version with identical payload for a disposable account.
    $version='1.4.999'
    $code='8864E068-2335-459F-A18E-A25B25E79B64'
    $file='UpgradeFixture.msi'
}
$before=$env:TEMP,$env:TMP
try{
    $env:TEMP=$work
    $env:TMP=$work
    . "$PSScriptRoot/Artwork.ps1"
    New-CourtArtwork "$repo/art/signet.bgra" $work
    # Links between repository files become web links in the installed guide.
    $guide=[IO.File]::ReadAllText("$repo/PLAY.md") -replace '\]\(([^):#]+(#[^)]*)?)\)',"](https://github.com/KirtusJ/The-Cinnabar-Sea/blob/v1.5.0/`$1)"
    [IO.File]::WriteAllText("$work/PLAY.md",$guide)
    $first=[IO.File]::ReadAllText("$repo/windows/README.md") -replace '\]\(\.\./([^)]+)\)',"](https://github.com/KirtusJ/The-Cinnabar-Sea/blob/v1.5.0/`$1)"
    [IO.File]::WriteAllText("$work/README.md",$first)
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
