# The Water Sits Down

![A plain red chair in an empty hall. Water has come in at the door.](files/docs/plates/WaterChair.png)

An expansion for The Cinnabar Sea: the timeline in which the Empire ends and nobody picks it up. Gonggong, the water god, asks if the chair is being used.

- Six offices at Red Stair that shut one by one
- Gonggong's reign, with audiences in which whatever you tell him becomes so, and six ways it can end
- 18 events in every part of the basin and 24 finds, one of them Mythic
- Red Stair takes the color of whoever holds it, and they choose what to do with it

**[Read the chapter](files/docs/Water.md)** · [Design notes, which tell everything](files/design/Water.md) · [The finds](files/design/Finds.md) · [What was tested](files/checks/Water.md)

[![The map in winter 753. A round lake with red roofs stands where the capital was, and the land around it is the color of water.](files/docs/shots/WaterMap.webp)](files/docs/Water.md)

## This folder

The expansion lives here on its own. The game in the rest of this repository does not have it, and neither do the v1.4.0 downloads.

`files/` holds the files that the expansion adds or replaces, in the places they have in the game. `assemble` copies the game into a new folder and lays them over it. It leaves your checkout as it is. It stops if one of the 26 files it replaces has changed in the game since; `main.sha256` lists them.

## Build it

From the root of this repository, in PowerShell 7:

~~~powershell
./timelines/water/assemble.ps1 -Out ../Water
~~~

or in a shell:

~~~sh
sh timelines/water/assemble.sh ../Water
~~~

Then go to the new folder and build as [the game's instructions](../../BUILD.md) say. They name what you need beside it.

**Windows**

~~~powershell
cd ../Water
./windows/build.ps1 -Humboldt ../Humboldt -Out ../Water-Windows
./windows/verify.ps1 -Folder ../Water-Windows/Play -Scratch ../Water-Smoke
~~~

**Linux**

~~~sh
cd ../Water
sh checks/below/linux.sh ../Humboldt ../Water-Linux
~~~

**Tailorbird OS**, as in [the guest build](../../tailorbird/README.md#build-from-source):

~~~powershell
cd ../Water
./tailorbird/build.ps1 -Tailorbird ../Tailorbird-OS -Humboldt ../Humboldt -Canary ../canary.exe -Out ../Water-Bird
./tailorbird/Play.ps1 -Folder ../Water-Bird
~~~

The asset pack of the game with this expansion has the SHA-256 `E0E5AC5B1921A515EC5D74A9C1867D574FA2AF1DB01783C507FB79DDD2A90ED3`.

Press **F** on the map.

Saves from v1.4.0 open in it. Keep a copy of them: a campaign that has been played on here should stay here.

## On Tailorbird OS

The expansion is a second checked program inside the game. On Tailorbird the system's own maker starts it, so the app list gives the game the right `programs`. The game pack is packed more tightly than in v1.4.0, and the startup partition has 1.7 MB left.

Under QEMU's emulation each call of the second program takes 0.2 to 0.6 seconds. Once an office has shut, the map makes one each time it is drawn.

## Other timelines

Each timeline has a folder of its own under `timelines/` and is built from the same game. They have not been tried together.
