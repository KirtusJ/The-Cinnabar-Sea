#requires -Version 7.2
# Recheck the portable release without reading or overwriting a player slot.
[CmdletBinding()]
param(
    [Parameter(Mandatory)][string]$Folder,
    [Parameter(Mandatory)][string]$Scratch,
    [string]$Post, [string]$Mouth, [string]$Table,
    [string]$GuestLedger, [string]$Ash
)
$ErrorActionPreference='Stop'
if(Test-Path -LiteralPath $Scratch){throw 'Use a new scratch folder.'}
$dir=(New-Item -ItemType Directory -Path $Scratch).FullName
$name='The Cinnabar Sea.exe'
$source=Join-Path $Folder $name
$expected=(Get-Content -LiteralPath (Join-Path $Folder 'SHA256SUMS.txt') -First 1).Split(' ')[0]
$box=(New-Item -ItemType Directory -Path (Join-Path $dir 'Courts 松 Δ')).FullName
$exe=Join-Path $box $name
Copy-Item -LiteralPath $source -Destination $exe
if((Get-FileHash -LiteralPath $exe).Hash -ne $expected){throw 'Unexpected program'}
function Invoke-SeaTrial([string]$Mode,[string]$Tag,[int]$Status=0){
    $log=Join-Path $dir "$Tag.log"
    $err=Join-Path $dir "$Tag.err"
    $proc=Start-Process -FilePath $exe -WorkingDirectory $dir -ArgumentList $Mode -PassThru -WindowStyle Hidden -RedirectStandardOutput $log -RedirectStandardError $err
    if(!$proc.WaitForExit(90000)){throw "Test process $($proc.Id) timed out"}
    $proc.Refresh()
    if($proc.ExitCode -ne $Status){throw "$Tag expected $Status, received $($proc.ExitCode), see $err"}
    Write-Host "$Tag passed with exit $Status"
}
if($Ash){Copy-Item (Join-Path $Ash $name) $exe -Force;Invoke-SeaTrial '--ash-test' 'ash'}
if($Post){Copy-Item (Join-Path $Post $name) $exe -Force;Invoke-SeaTrial '--below-test' 'below'}
if($Mouth){
    Copy-Item (Join-Path $Mouth $name) $exe -Force
    Invoke-SeaTrial '--ninth-test' 'ninth'
    Invoke-SeaTrial '--ninth-branches' 'branches'
}
if($Table){
    Copy-Item (Join-Path $Table $name) $exe -Force
    foreach($m in 'people','booth','reunion','collect'){Invoke-SeaTrial "--below-$m" $m}
}
Copy-Item $source $exe -Force
Invoke-SeaTrial '--self-test' 'campaign'
$done=Join-Path $box 'Cinnabar-check.sav'
$ledger=Join-Path $box 'Cinnabar-1.sav'
$first=(Get-FileHash -LiteralPath $done).Hash
if((Get-Item -LiteralPath $done).Length -ne 57344 -or (Test-Path (Join-Path $dir 'Cinnabar-check.sav'))){throw 'Unexpected ledger placement or size'}
Copy-Item -LiteralPath $done -Destination $ledger
Invoke-SeaTrial '--check-save' 'finished'
if($GuestLedger){
    Copy-Item -LiteralPath $GuestLedger -Destination $ledger -Force
    Invoke-SeaTrial '--check-save' 'guest'
    if((Get-FileHash -LiteralPath $ledger).Hash -ne (Get-FileHash -LiteralPath $GuestLedger).Hash){throw 'Changed imported game'}
}
$b=[IO.File]::ReadAllBytes($done)
$b[14000]=$b[14000] -bxor 1
[IO.File]::WriteAllBytes($ledger,$b)
Invoke-SeaTrial '--check-save' 'checksum' 12
[IO.File]::WriteAllBytes($ledger,$b[0..1734])
Invoke-SeaTrial '--check-save' 'truncated' 12
$guard=[IO.File]::Open($done,'Open','Read','Read')
try{Invoke-SeaTrial '--self-test' 'lock' 13}finally{$guard.Dispose()}
if((Get-FileHash -LiteralPath $done).Hash -ne $first -or (Test-Path "$done.tmp")){throw 'Failure damaged the previous ledger or left an incomplete write'}
Invoke-SeaTrial '--preview' 'preview'
$frame=(Get-FileHash -LiteralPath "$dir/preview.log").Hash
if($frame -ne '993CCAE2F4913BF3B99E3C88FB74269A57D227571F698649201A68C912F2C79F'){throw 'Opening frame differs from the reference rendering'}
[IO.File]::Move("$dir/preview.log","$dir/preview.bmp")
Write-Host "Verified EXE $expected"
Write-Host "Final ledger $first"
Write-Host "Opening BMP $frame"
