#requires -Version 7.2
# Copies the game from this checkout into a new folder and lays The Water Sits Down over it.
# Nothing in the checkout changes. Build from the new folder as usual.
[CmdletBinding()]
param([Parameter(Mandatory)][string]$Out)
$ErrorActionPreference='Stop'
$root=(Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '../..')).Path
if(Test-Path -LiteralPath $Out){throw 'Use a new output folder.'}
$full=$ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($Out)
if("$full/".Replace('\','/').StartsWith("$root/".Replace('\','/'),[StringComparison]::OrdinalIgnoreCase)){throw 'Choose a folder outside the checkout.'}
# The expansion replaces these files of the game, so they have to be the ones it was made from.
foreach($line in Get-Content -LiteralPath "$PSScriptRoot/main.sha256"){
    $sum,$file=$line -split '  ',2
    if((Get-FileHash -LiteralPath (Join-Path $root $file)).Hash -ne $sum){throw "$file has changed in the game since this expansion was made. Bring files/$file up to date first."}
}
$dest=(New-Item -ItemType Directory -Path $full).FullName
Get-ChildItem -LiteralPath $root -Force | Where-Object Name -notin '.git','timelines' | Copy-Item -Destination $dest -Recurse -Force
Copy-Item -Path "$PSScriptRoot/files/*" -Destination $dest -Recurse -Force
Write-Host "The game with The Water Sits Down is in $dest"
