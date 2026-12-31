# Native setup resources. The same 64px BGRA signet is embedded in the game.
function New-CourtArtwork([string]$Signet,[string]$Work) {
    Add-Type -AssemblyName System.Drawing
    $raw=[IO.File]::ReadAllBytes($Signet)
    if($raw.Length -ne 16384){throw 'Expected the 64 by 64 court seal'}
    $seal=[Drawing.Bitmap]::new(64,64,[Drawing.Imaging.PixelFormat]::Format32bppArgb)
    $lock=$seal.LockBits([Drawing.Rectangle]::new(0,0,64,64),'WriteOnly',$seal.PixelFormat)
    try{[Runtime.InteropServices.Marshal]::Copy($raw,0,$lock.Scan0,$raw.Length)}
    finally{$seal.UnlockBits($lock)}

    # Single PNG-backed icon for Installed Apps.
    $png=[IO.MemoryStream]::new()
    $ico=[IO.BinaryWriter]::new([IO.File]::Create("$Work/Seal.ico"))
    try{
        $seal.Save($png,[Drawing.Imaging.ImageFormat]::Png)
        $ico.Write([byte[]](0,0,1,0,1,0,64,64,0,0,1,0,32,0))
        $ico.Write([int]$png.Length)
        $ico.Write([int]22)
        $ico.Write($png.ToArray())
    }finally{$ico.Dispose();$png.Dispose()}

    # WiX reserves the right-hand portion for native text and controls.
    foreach($height in 312,58){
        $canvas=[Drawing.Bitmap]::new(493,$height,[Drawing.Imaging.PixelFormat]::Format24bppRgb)
        $g=[Drawing.Graphics]::FromImage($canvas)
        $gold=[Drawing.Pen]::new([Drawing.Color]::FromArgb(218,176,107),1)
        $ink=[Drawing.SolidBrush]::new([Drawing.Color]::FromArgb(13,44,47))
        try{
            $g.Clear([Drawing.Color]::White)
            $g.SmoothingMode='AntiAlias'
            if($height -eq 58){
                $g.DrawImage($seal,440,6,44,44)
                $g.DrawLine($gold,0,57,492,57)
                $name='Banner'
            }else{
                $g.FillRectangle($ink,0,0,163,312)
                $g.DrawLine($gold,161,0,161,311)
                $g.DrawLine($gold,157,0,157,311)
                $g.DrawEllipse($gold,33,37,92,92)
                $g.DrawImage($seal,47,51,64,64)
                $g.SetClip([Drawing.Rectangle]::new(0,0,157,312))
                # Three mountain ridges receding into the strait.
                foreach($layer in 0,1,2){
                    $ink.Color=[Drawing.Color]::FromArgb((46-10*$layer),(90-20*$layer),(87-16*$layer))
                    for($x=0;$x -lt 157;$x++){
                        $s=[Math]::Sin(($x+31*$layer)/25)+0.52*[Math]::Sin(($x+18*$layer)/9)
                        $y=[int](177+26*$layer-21*$s-2*[Math]::Cos($x/2))
                        $g.FillRectangle($ink,$x,$y,1,312-$y)
                    }
                }
                for($row=0;$row -lt 4;$row++){
                    for($col=-1;$col -lt 8;$col++){
                        $g.DrawArc($gold,($col*23+($row%2)*11),(267+11*$row),23,14,180,180)
                    }
                }
                $name='Welcome'
            }
            $canvas.Save("$Work/$name.bmp",[Drawing.Imaging.ImageFormat]::Bmp)
        }finally{$g.Dispose();$ink.Dispose();$gold.Dispose();$canvas.Dispose()}
    }
    $seal.Dispose()
}
