#requires -Version 7.2
# Build the linked desktop application in an existing output directory.
# The game book, press banks and platform-specific image are handled by the caller.
[CmdletBinding()]
param(
    [Parameter(Mandatory)][string]$Humboldt,
    [Parameter(Mandatory)][string]$Out
)
$ErrorActionPreference='Stop'
$homeHB=(Resolve-Path -LiteralPath $Humboldt).Path
$src=Join-Path $homeHB 'src'
$hb=Join-Path $homeHB $(if($IsWindows){'humboldt.exe'}else{'humboldt'})
$dest=(Resolve-Path -LiteralPath $Out).Path
$profileSource=Join-Path $PSScriptRoot 'ashprofile.txt'
$limits=@('--memory','1000000000','--steps','15000000000')
function Invoke-AshStage {
    & $hb run @args
    if($LASTEXITCODE){throw "Humboldt failed at $($args[0])"}
}
function Test-AshTool([string]$file,[string]$expected) {
    $actual=(Get-FileHash -LiteralPath $file).Hash
    if($actual -ne $expected){throw "Unexpected input $file, SHA256 $actual (expected $expected)"}
}
Test-AshTool "$src/make.hn" 'B42083F933230150905F772CABE1A25C3857F37499BED6B911E9F68B6F829592'
Test-AshTool "$src/x64.hn" 'FF3A875D4466BCB5729385EBFB483B8030C40030FA054204666CD36BCA526FD9'
Invoke-AshStage $profileSource "$src/make.hn" =make --output "$dest/ashmake.hn" @limits
Invoke-AshStage $profileSource "$src/x64.hn" =code --output "$dest/ashcode.hn" @limits
Invoke-AshStage "$dest/ashmake.hn" "$dest/app.txt" --output "$dest/app.hb" @limits
Invoke-AshStage "$dest/ashcode.hn" "$dest/app.hb" --output "$dest/app.eh" @limits
$ok=Invoke-AshStage "$src/eh02.hb" "$dest/app.eh"
if($ok -ne '1'){throw 'Emperor refused the application'}
Write-Host "Emperor accepted $((Get-Item -LiteralPath "$dest/app.hb").Length) bytes of static desktop HB03"
