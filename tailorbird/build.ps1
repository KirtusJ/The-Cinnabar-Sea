#requires -Version 7.2
[CmdletBinding()]
param(
    [Parameter(Mandatory)][string]$Tailorbird,
    [Parameter(Mandatory)][string]$Humboldt,
    [Parameter(Mandatory)][string]$Canary,
    [Parameter(Mandatory)][string]$Out,
    [string]$Modules,
    [string]$TrialLedger,
    [string]$TrialWater,
    [string]$TrialAsh,
    [switch]$Trial
)
# Host orchestration only. No original checkout is modified.
$ErrorActionPreference='Stop'
$rev='8af82692479d54d6aa11be3a46fb4cc280439885'
$pin='BB9A8001EED21E6FA4C48AE9E031A4D6328B7A2B5079137EFC29387EFF175248'
$game=Split-Path $PSScriptRoot -Parent
$os=(Resolve-Path -LiteralPath $Tailorbird).Path.Replace('\','/')
$homeHB=(Resolve-Path -LiteralPath $Humboldt).Path
$elf=Join-Path $homeHB 'humboldt'
$hb=if($IsWindows){Join-Path $homeHB 'humboldt.exe'}else{$elf}
$cc=(Resolve-Path -LiteralPath $Canary).Path
if($Modules){$Modules=(Resolve-Path -LiteralPath $Modules).Path}
if($TrialLedger){
    if(!$Trial){throw 'A comparison ledger is only for the diagnostic image.'}
    $TrialLedger=(Resolve-Path -LiteralPath $TrialLedger).Path
    if((Get-Item -LiteralPath $TrialLedger).Length -ne 57344){throw 'Expected a 56 KiB test ledger.'}
}
if($TrialWater){
    if(!$Trial){throw 'A ledger of the water is only for the diagnostic image.'}
    $TrialWater=(Resolve-Path -LiteralPath $TrialWater).Path
    if((Get-Item -LiteralPath $TrialWater).Length -ne 57344){throw 'Expected a 56 KiB ledger of the water.'}
}
if($TrialAsh){
    if(!$Trial){throw 'A ledger of the Ash is only for the diagnostic image.'}
    $TrialAsh=(Resolve-Path -LiteralPath $TrialAsh).Path
    if((Get-Item -LiteralPath $TrialAsh).Length -ne 57344){throw 'Expected a 56 KiB ledger of the Ash.'}
}
if(Test-Path -LiteralPath $Out){throw 'Use a fresh output directory.'}
$dest=(New-Item -ItemType Directory -Path $Out).FullName
$tree=(New-Item -ItemType Directory -Path "$dest/os").FullName
$src=(New-Item -ItemType Directory -Path "$dest/src").FullName
$limits=@('--memory','1000000000','--steps','15000000000')
$sys=@('--read','.','--allow','programs','--allow','log','--memory','1800000000','--steps','1000000000000')
function Invoke-BirdTool {
    $exe,$other=$args
    & $exe @other
    if($LASTEXITCODE -ne 0){throw "$exe $($other[0]) failed ($LASTEXITCODE)"}
}
function Test-BirdModule([string]$name) {
    Invoke-BirdTool $cc check "$name.canary"
    $report=@(Invoke-BirdTool $cc show "$name.canary")
    $report | Set-Content -Path "$dest/$name.says" -Encoding utf8
    $total=[BitConverter]::ToUInt32([IO.File]::ReadAllBytes("$tree/$name.canary"),12)
    $count=0
    $open=$false
    foreach($line in $report){
        if($line -match 'may never end'){throw "Canary could not establish termination in $name"}
        if($line -match '^fn '){
            if($open){throw "Missing function report for $name"}
            $open=$true
        }
        if($line -match '^  # [0-9]+ bytes, always ends(,|$)'){
            if(!$open){throw "Extra function report for $name"}
            $open=$false
            $count++
        }
    }
    if($open -or !$total -or $total -ne $count){throw "Incomplete checks for $name"}
    Write-Host "$name checked all $count functions"
}
function Add-BirdLines([string]$file,[string]$rows){
    $path=Join-Path $tree $file
    [IO.File]::WriteAllText($path,([IO.File]::ReadAllText($path).TrimEnd()+"`n"+$rows.Trim()+"`n").Replace("`r",""))
}
$before=@($env:TEMP,$env:TMP,$env:TMPDIR)
Push-Location $dest
try {
    $env:TEMP=$dest
    $env:TMP=$dest
    $env:TMPDIR=$dest
    Invoke-BirdTool git -c "safe.directory=$os" -C $os archive -o "$dest/tree.tar" $rev -- . ':(exclude)tailorbird.iso' ':(exclude)acr'
    Invoke-BirdTool tar -xf "$dest/tree.tar" -C $tree
    Set-Location $game
    Invoke-BirdTool $hb run source/glaze.txt --output "$dest/dyes" @limits
    Invoke-BirdTool $hb run source/atlas.txt art/earth.hg art/cities.hg art/pandas.hg "$dest/dyes" --read art --output "$dest/models" @limits
    Invoke-BirdTool $hb run source/library.txt catalog/basin.txt catalog/spine.txt catalog/tide.txt catalog/accounts.txt --read catalog --output "$dest/book"
    Invoke-BirdTool $hb run source/bundle.txt "$dest/models" art/compass.bin art/letters.pack "$dest/book" --output "$dest/game.pack" @limits
    if((Get-FileHash "$dest/game.pack").Hash -ne '6DFC9F56269757C27F72DE20DF4C04E99312D8BDD381592BDF0341D2C8334763'){throw 'Unexpected main asset pack'}
    # The whole pack is larger than the startup partition. The game unfolds it.
    Invoke-BirdTool $hb run source/squeeze.txt "$dest/game.pack" --output "$tree/sea.pack" @limits
    Copy-Item source/*.txt $src
    Copy-Item "$PSScriptRoot/*.txt" $src -Force
    $entry=if($Trial){'=trial'}else{'=bird'}
    Invoke-BirdTool $hb run source/weave.txt $entry --read $src --output "$dest/woven.txt" @limits
    Invoke-BirdTool $hb run source/pressbanks.txt "$dest/woven.txt" =bird --output "$dest/pressed.txt" @limits
    Invoke-BirdTool $hb run source/busiest.txt "$dest/pressed.txt" --output "$tree/programs/cinnabar.txt" @limits
    Invoke-BirdTool $hb run source/pressbanks.txt "$dest/woven.txt" =birdwords --output "$dest/labels.bin" @limits
    $reader=[IO.BinaryReader]::new([IO.File]::OpenRead("$dest/labels.bin"))
    try {
        $count=$reader.ReadUInt32()
        $labels=for($i=0;$i -lt $count;$i++){
            $length=$reader.ReadUInt32()
            $block=$reader.ReadBytes($length)
            if($block.Length -ne $length){throw 'Incomplete label bank'}
            [IO.File]::WriteAllBytes("$tree/sea.$i",$block)
            "file sea.$i sea.$i"
        }
        if($reader.BaseStream.Position -ne $reader.BaseStream.Length){throw 'Unexpected label data'}
        Add-BirdLines 'system.txt' ($labels -join "`n")
    }finally{$reader.Dispose()}
    Invoke-BirdTool $hb make "$tree/programs/cinnabar.txt" --output "$dest/cinnabar.hb"
    Invoke-BirdTool $hb code "$dest/cinnabar.hb" "$dest/cinnabar.eh"
    $ok=Invoke-BirdTool $hb run "$homeHB/src/eh02.hb" "$dest/cinnabar.eh"
    if($ok -ne '1'){throw 'Emperor refused game code'}
    # The second program, source/fall.txt. The system compiles and keeps it as a part of its own.
    Invoke-BirdTool $hb run source/weave.txt =fall --read source --output "$dest/fall.woven" @limits
    Invoke-BirdTool $hb run source/busiest.txt "$dest/fall.woven" --output "$tree/programs/seafall.txt" @limits
    Invoke-BirdTool $hb make "$tree/programs/seafall.txt" --output "$dest/fall.hb"
    Invoke-BirdTool $hb code "$dest/fall.hb" "$dest/fall.eh"
    $ok=Invoke-BirdTool $hb run "$homeHB/src/eh02.hb" "$dest/fall.eh"
    if($ok -ne '1'){throw 'Emperor refused the code of the second program'}
    # The third program, tailorbird/pages/seaash.txt: pages the first has no room for.
    $pages=(New-Item -ItemType Directory -Path "$dest/pages").FullName
    Copy-Item source/*.txt $pages
    Copy-Item "$PSScriptRoot/pages/*.txt" $pages -Force
    Invoke-BirdTool $hb run source/weave.txt =seaash --read $pages --output "$dest/ash.woven" @limits
    Invoke-BirdTool $hb run source/busiest.txt "$dest/ash.woven" --output "$tree/programs/seaash.txt" @limits
    Invoke-BirdTool $hb make "$tree/programs/seaash.txt" --output "$dest/ash.hb"
    Invoke-BirdTool $hb code "$dest/ash.hb" "$dest/ash.eh"
    $ok=Invoke-BirdTool $hb run "$homeHB/src/eh02.hb" "$dest/ash.eh"
    if($ok -ne '1'){throw 'Emperor refused the code of the third program'}
    Copy-Item "$PSScriptRoot/cinnabar.icon" "$tree/assets/icons/"
    Add-BirdLines 'system.txt' @"
program cinnabar programs/cinnabar.txt
program seafall programs/seafall.txt
program seaash programs/seaash.txt
file cinnabar.icon assets/icons/cinnabar.icon
file sea.pack sea.pack
file programs/cinnabar.txt programs/cinnabar.txt
"@
    Add-BirdLines 'assets/apps.txt' 'cinnabar|The Cinnabar Sea|Grand strategy. Lead one of fifteen courts through two hundred harvests|files single programs|768'
    if($TrialLedger){
        Copy-Item -LiteralPath $TrialLedger -Destination "$tree/compare.sav"
        Add-BirdLines 'system.txt' 'file compare.sav compare.sav'
    }
    if($TrialWater){
        Copy-Item -LiteralPath $TrialWater -Destination "$tree/water.sav"
        Add-BirdLines 'system.txt' 'file water.sav water.sav'
    }
    if($TrialAsh){
        Copy-Item -LiteralPath $TrialAsh -Destination "$tree/ash.sav"
        Add-BirdLines 'system.txt' 'file ash.sav ash.sav'
    }
    Set-Location $tree
    if($Modules){
        foreach($file in 'kernel.canary','hall.canary'){
            Copy-Item -LiteralPath "$Modules/$file" -Destination .
        }
    }else{
        $kernel='layout frames own memory process sheets message say sha journal stalls end lend begin random devices rooms power event boot doors'.Split(' ') | ForEach-Object {"kernel/$_.txt"}
        Invoke-BirdTool $cc make @kernel -o kernel.canary
        $hall=@(
            foreach($dir in 'hall','engine','macaw/kernels'){
                Get-ChildItem "$dir/*.txt" -Name | Sort-Object -CaseSensitive | ForEach-Object {"$dir/$_"}
            }
            'lamp/loops.txt'
            'lamp/rows.txt'
            "$game/engine/render.txt"
            "$game/engine/lens.txt"
        )
        Invoke-BirdTool $cc make @hall -o hall.canary
    }
    Test-BirdModule kernel
    Test-BirdModule hall
    Invoke-BirdTool $cc humboldt hall.canary $elf -o hall.humboldt --needs avx2
    Invoke-BirdTool $hb run build.txt system.txt '=hall-sum' @sys --output "$dest/hall-sum"
    if([Convert]::ToHexString([IO.File]::ReadAllBytes("$dest/hall-sum")) -ne $pin){throw 'Unexpected shared renderer. Review the source and contracts before pinning another hall.'}
    $old='data APPROVED_HALL = 19 eb 2b 54 30 6d b3 ff 81 67 bd e0 9d e7 c2 e8 f4 7d 04 90 ee a3 34 9c dc 79 dd 35 b5 f7 3b 9b'
    $new='data APPROVED_HALL = '+($pin.ToLowerInvariant() -replace '(..)(?=.)','$1 ')
    $build=[IO.File]::ReadAllText("$tree/build.txt")
    if(!$build.Contains($old)){throw 'The upstream hall pin has changed'}
    [IO.File]::WriteAllText("$tree/build.txt",$build.Replace($old,$new))
    $iso=if($Trial){'Cinnabar-Trial.iso'}else{'Cinnabar-Tailorbird.iso'}
    Invoke-BirdTool $hb run build.txt system.txt @sys --output "$dest/$iso" 2> "$dest/build.log"
    # Upstream's FAT32 layout. Check the directory size before handing off.
    $image=[IO.File]::ReadAllBytes("$dest/$iso")
    $efi=[BitConverter]::ToUInt32($image,(2048+32+2*1024)*512+1116)
    if($efi -le 0 -or $efi -gt (131072-32-2048-4)*512){throw 'UEFI payload exceeds the startup partition'}
    Write-Host "UEFI payload is $efi bytes"
    $hash=(Get-FileHash "$dest/$iso").Hash
    [IO.File]::WriteAllText("$dest/$iso.sha256","$hash  $iso`n")
    Write-Host "$dest/$iso  $hash"
}finally{
    Pop-Location
    $env:TEMP,$env:TMP,$env:TMPDIR=$before
}
