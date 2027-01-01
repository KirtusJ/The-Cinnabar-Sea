# The Cinnabar Sea · The Empire Below

## The Common Table

This portable expansion includes The Empire Below and The Ninth Mouth. Extract the folder to its own writable location. Press **U**, **4** at the title for the Peach Ford story. Press **U**, **1** for a long campaign. Inside the post, use **P** for People, **B** for back room jobs and **I** for items. In Items, select a piece and press **1** to acquire, **2** to use. Saves live beside the executable. Keep a copy of an original ledger before moving it into this edition.

**Windows x64** · 15 courts · Spring 684 through winter 883

Run **The Cinnabar Sea.exe** from its own writable folder. Press **U** at court selection, then **1** for the selected house, **2** for Tao in exile, **3** for Hei at the sorting room or **4** for the last crossing from Peach Ford. Use **U** from the map to open the post. **V** toggles the night routes after you have commissioned the post. The original campaign remains available through **Enter**.

The first letter displayed after choosing a court belongs to the ordinary court. Answer it with **1** or **2**. At the post, select a destination and parcel, then press **Enter**. Press **Esc** and close the year with **Enter**. Your courier moves one leg. **U** shows arrival receipts. The in-game Guide covers heat, trade, civic halls and the assembly.

This is a portable expansion build. The previous release links below are for the older base game. Keep its saves in a separate folder. Opening a copy of an existing game and pressing **U**, then **1** commissions the post from that year onward. Save to a new slot.

## Earlier downloads

[Windows installer (.msi)](https://github.com/KirtusJ/The-Cinnabar-Sea/releases/download/v1.3.0/The-Cinnabar-Sea-windows-x64.msi) · [Portable ZIP](https://github.com/KirtusJ/The-Cinnabar-Sea/releases/download/v1.3.0/The-Cinnabar-Sea-windows-x64.zip) · [Installer checksum](https://github.com/KirtusJ/The-Cinnabar-Sea/releases/download/v1.3.0/The-Cinnabar-Sea-windows-x64.msi.sha256)

## The Ninth Mouth on main

In a new build, press **J**, then **2** for Iro's last winter against the whale. Choose a flag under **The fleet**, send a crew with **1**, **2** or **3**, and return to the map with **Esc**. **Enter** closes the year. **N** reopens the hunt. Press **R**, then **Y** at the result to try another ending. The published v1.3.0 packages above predate these chapters. [Chapter guide](https://github.com/KirtusJ/The-Cinnabar-Sea/blob/main/docs/Ninth.md)

## Take a seat

**Installer** · Open the MSI, choose a writable folder for this account and finish setup. The default is `%LOCALAPPDATA%\The Cinnabar Sea`. Launch **The Cinnabar Sea** from Start. To remove the game, open **Settings → Apps → Installed apps**. Uninstalling leaves campaign saves in their folder.

**Portable** · Extract the ZIP into a separate writable folder and open **The Cinnabar Sea.exe**. Keep the portable game separate from the install folder so that uninstalling cannot remove a portable copy.

Both packages contain the same unsigned offline game. The MSI is also unsigned. To verify the download in PowerShell, compare the result below with the installer checksum linked above.

~~~powershell
Get-FileHash .\The-Cinnabar-Sea-windows-x64.msi -Algorithm SHA256
~~~

Click a banner and press Enter. Yun opens with two genuine warrants for the same grain. Hei controls the seven locks. Its first winter brings a widow, a rope and a demand for a toll.

| Action | Control |
|---|---|
| Choose, inspect, issue an order | Left click |
| Move and zoom | Drag the map, use the wheel or + and − |
| Restore the world view | Home |
| Advance one year | Enter |
| Run or pause | Space |
| Armies, trade, letters, historical atlas | A, T, B, Y |
| Save or load | S |
| Back or open the menu | Esc or right click |
| Borderless full screen and back | F11 |

## Keep a campaign

Moving from the ZIP to the installer? Close both copies and back up your saves. If you changed the default folder, check the **Target** field in the installed shortcut's properties. Copy the desired `Cinnabar-*.sav` files into that folder, leaving existing ledgers intact. Press **S** in the game to load. Setup does not search your computer for portable saves.

**Save manually before quitting.** Press S during a dispatch to save it unanswered. The three manual ledgers are `Cinnabar-1.sav` through `Cinnabar-3.sav`. The automatic decade ledger is `Cinnabar-0.sav`. They follow the executable's folder even when a shortcut starts elsewhere. Back up your ledgers before moving or updating the game. Use a separate writable folder per player. Avoid running two copies against one set of ledgers.

If saving fails, keep the game open. Check that the drive is still present, close any tool locking the target and try another slot. Each save writes and reads back a temporary file before replacing the old ledger. A lost drive can still lose work. The game has no network or audio dependency.

## Check the executable

In PowerShell in this folder, the following launches a hidden Windows test. It uses the scratch file `Cinnabar-check.sav` beside the executable and leaves slots 0 through 3 alone.

~~~powershell
& '.\The Cinnabar Sea.exe' --self-test | Out-Host
~~~

The test posts window messages, exercises resizing and F11, compares GDI frames, plays 200 winters without waiting and reloads the ending. The optional `--check-save` reads slot 1 and checks a pending ruling in memory only. The optional `--preview` sends a 1920 × 1080 BMP to standard output. Use a binary stream for the latter. The normal game takes no switches.

[Build the executable](https://github.com/KirtusJ/The-Cinnabar-Sea/blob/main/DesktopPorts.md#reproduce) · [Package the MSI](https://github.com/KirtusJ/The-Cinnabar-Sea/tree/main/packaging/windows)
