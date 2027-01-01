# The three wakes

| 690 · The drowned court | 750 · The price of a roof | 850 · The last invitation |
| --- | --- | --- |
| ![An entire city on the whale's back](ninth.png) | ![The judge at the tide line](ninth2.png) | ![A second Red Stair in the whale's throat](ninth3.png) |

The [hunt](../../docs/Ninth.md) uses the three top-down BGRA plates in [catalog](../../catalog). Each is 690 × 412 pixels. These PNGs are the lossless input to the converter and the [field atlas](../../docs/atlas/README.md). The fluke seal and map markers are drawn by [beacon.txt](../../source/beacon.txt).

The three Python scripts generate the original vector scenes. The second and third share **coasts.py**. To inspect the drawings, copy this directory to a scratch folder and run the following there with Python 3 and PowerShell 7. No Python packages are required.

~~~powershell
python -B engrave.py --svg-only
python -B return.py --svg-only
python -B eclipse.py --svg-only
foreach($n in 'ninth','ninth2','ninth3'){
    & ./native-art.ps1 -InputPng "./$n.png" -OutputBGRA "./$n.bgra"
}
~~~

Omit **--svg-only** to rerasterize in headless Chrome for Windows. The exact pixels may depend on the Chrome build. The included PNGs reproduce the pinned plates directly. The converter checks size, opacity and sample colors before writing. No part of the game calls the generator or a browser.
