# Start the standalone build with a persistent private copy of the disk.
[CmdletBinding()]
param(
    [string]$Qemu,
    [string]$Firmware,
    [string]$Folder=$PSScriptRoot,
    [switch]$PrepareOnly
)
$ErrorActionPreference='Stop'
$Folder=(Resolve-Path -LiteralPath $Folder).Path
$iso=Join-Path $Folder 'Cinnabar-Tailorbird.iso'
$disk=Join-Path $Folder 'Cinnabar-World.img'
if(!(Test-Path -LiteralPath $disk)){
    $expected=(Get-Content -LiteralPath "$iso.sha256" -First 1).Split(' ')[0]
    if((Get-FileHash -LiteralPath $iso -Algorithm SHA256).Hash -ne $expected){throw 'The boot image does not match its checksum.'}
    # Never expose a partial first copy as an existing campaign.
    # File.Move without overwrite also protects another launcher's world.
    $candidate="$disk.$([Guid]::NewGuid().ToString('N')).partial"
    try{
        [IO.File]::Copy($iso,$candidate,$false)
        if((Get-FileHash -LiteralPath $candidate -Algorithm SHA256).Hash -ne $expected){
            throw 'The new disk was not copied intact. Check the drive before trying again.'
        }
        [IO.File]::Move($candidate,$disk)
    }finally{
        if([IO.File]::Exists($candidate)){[IO.File]::Delete($candidate)}
    }
}
if((Get-Item -LiteralPath $disk).Length -ne 101732352){throw 'Unexpected campaign disk size. Keep a backup of your disk and check the build.'}
if($PrepareOnly){return $disk}
if(!$Qemu){
    $cmd=Get-Command qemu-system-x86_64 -CommandType Application -ErrorAction SilentlyContinue | Select-Object -First 1
    if($cmd){$Qemu=$cmd.Source}
    elseif($env:ProgramFiles){$Qemu=Join-Path $env:ProgramFiles 'qemu/qemu-system-x86_64.exe'}
}
if(!$Qemu -or !(Test-Path -LiteralPath $Qemu)){throw 'Supply -Qemu with the path to qemu-system-x86_64.'}
if(!$Firmware){
    foreach($path in @((Join-Path (Split-Path $Qemu -Parent) 'share/edk2-x86_64-code.fd'),'/usr/share/OVMF/OVMF_CODE_4M.fd','/usr/share/qemu/edk2-x86_64-code.fd')){
        if(Test-Path -LiteralPath $path){$Firmware=$path; break}
    }
}
if(!$Firmware -or !(Test-Path -LiteralPath $Firmware)){throw 'Supply -Firmware with the x86-64 UEFI code file.'}
$fw=(Resolve-Path -LiteralPath $Firmware).Path.Replace(',',',,')
$drive=$disk.Replace(',',',,')
Write-Host 'Press Super in Tailorbird, type Cinnabar and press Enter. Ctrl+Alt+G releases the pointer.'
& $Qemu -machine q35 -cpu max -accel tcg -m 2048 -smp 2 -vga std -nic none -monitor none -serial none -drive "if=pflash,format=raw,readonly=on,file=$fw" -drive "file=$drive,format=raw,if=virtio"
if($LASTEXITCODE){throw "QEMU exited with status $LASTEXITCODE"}
