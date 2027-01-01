# Re-issue the native illustration from its original opaque PNG without scaling.
param(
    [string]$InputPng = (Join-Path $PSScriptRoot 'ninth.png'),
    [string]$OutputBGRA = (Join-Path $PSScriptRoot 'ninth.bgra')
)
$ErrorActionPreference='Stop'
Add-Type -AssemblyName System.Drawing
$img=[System.Drawing.Bitmap]::new((Resolve-Path -LiteralPath $InputPng).Path)
try {
    if ($img.Width -ne 690 -or $img.Height -ne 412) {throw 'Expected 690 x 412.'}
    $bounds=[System.Drawing.Rectangle]::new(0,0,690,412)
    $row=690*4
    $bgra=[byte[]]::new($row*412)
    $lock=$img.LockBits($bounds,[System.Drawing.Imaging.ImageLockMode]::ReadOnly,[System.Drawing.Imaging.PixelFormat]::Format32bppArgb)
    try {
        for($y=0;$y -lt 412;$y++) {
            $here=[System.IntPtr]::Add($lock.Scan0,($y*$lock.Stride))
            [System.Runtime.InteropServices.Marshal]::Copy($here,$bgra,($row*$y),$row)
        }
    } finally {$img.UnlockBits($lock)}
    for($n=3;$n -lt $bgra.Length;$n+=4) {
        if($bgra[$n] -ne 255) {throw "Transparency at $n"}
    }
    for($y=0;$y -lt 412;$y+=7) {
        for($x=0;$x -lt 690;$x+=5) {
            $pixel=$img.GetPixel($x,$y)
            if([BitConverter]::ToInt32($bgra,(($y*690+$x)*4)) -ne $pixel.ToArgb()) {throw "Mismatch at $x, $y"}
        }
    }
    $path=$ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($OutputBGRA)
    [IO.File]::WriteAllBytes($path,$bgra)
    Get-FileHash -LiteralPath $path | Format-List
} finally {
    $img.Dispose()
}
