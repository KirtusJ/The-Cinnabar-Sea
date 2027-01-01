[![The Water Sits Down. The throne was empty, so he asked. A red chair stands on a stair in front of the moon. A clerk with an umbrella holds on to the steps. Gonggong, with a long tired face and red hair, has curled his whole dark body around them and looks away](brand/Banner.webp)](files/docs/Water.md)

<p align="center"><b><a href="#meet-him">Meet him</a></b> · <a href="files/docs/Water.md">The chapter</a> · <a href="#build-it">Build it</a> · <a href="CATALOGUE.md">Catalogue</a> · <a href="files/checks/Water.md">What was tested</a></p>

# The Water Sits Down

*An expansion for The Cinnabar Sea. The Empire ends and nobody picks it up. Then somebody asks, very politely, if the chair is being used.*

He is Gonggong, the old god of the flood. He does not conquer. He comes as far as your door, stops at the sill and wipes his feet. Under him there is rice and there is peace. Every few winters he asks you something. **He believes whatever you tell him, and then it is so.**

You do not have to get rid of him. You can live under him for a hundred and fifty years, and the last account will say that you lived. It will also say what you lent him, and in which winter.

| Winter 731 | Winter 741 |
|---|---|
| [![The map in winter 731, in the colors of its houses](files/docs/shots/WaterBefore.webp)](files/docs/shots/WaterBefore.webp) | [![The same map ten winters later. Most of the land is the color of deep water, two districts are white, and a round lake with red roofs stands where the capital was](files/docs/shots/WaterAfter.webp)](files/docs/shots/WaterAfter.webp) |
| One of six offices is still lit at Red Stair. | He has been in the chair since 732. Five courts have knelt. |

One campaign of Iro, ten winters apart. Dark water stands where he has been. White is salt: a court said no.

![](brand/Tide.svg)

## Meet him

In an ordinary campaign he is rare. He sat down in 9 of 160 campaigns without a player and in 13 of 120 with the computer playing one. So here are three saves from that campaign of Iro. It was played by the computer, from 684, with nothing set by hand.

Put them into the folder of a **new** build, beside the game, before you play anything else there. They take its three save slots. Press **S** to load one, then **F** for the water.

| Save | Where you are | Try this |
|---|---|---|
| [**1**](saves/Cinnabar-1.sav) · Winter 731 | Five offices are dark. Rites is still lit | End the year and he sits down. Or relight the couriers first. When we did, he had still not come by 743 |
| [**2**](saves/Cinnabar-2.sav) · Winter 740 | The water is at your door, at the height of a person | Answer it. If you kneel, he sends for you the next winter |
| [**3**](saves/Cinnabar-3.sav) · Winter 751 | Nine courts are on their knees, and so are you. Three channels have been cut in secret. A find is waiting | Look at your shelf, and at what he holds of yours |

[![He asks Iro how much rice it has. The answers are 82, 41 and 123, and beside them is what he saw on the dry road](files/docs/shots/WaterAudience.webp)](files/docs/shots/WaterAudience.webp)

*Winter 741, after kneeling in save 2. You have 82 rice. Say 41, and you have 41. Say 123, and he lends you the rest.*

![](brand/Tide.svg)

## What is in it

- **Six offices at Red Stair.** They shut one by one, each for a reason you can read. You may relight one, or carry one home and sell the furniture.
- **A reign.** Kneel, ask for time, move inland or say no. Red Stair changes with every few courts that kneel.
- **Audiences.** One question, three answers, and he remembers all of them with the year. Each time the game also plays ten winters without him, and he tells you what he saw.
- **Six ways it can end.** In two of them he is still there in 883. None is called a defeat.
- **Eighteen finds to come across,** three in each of five regions and three that reach everybody. They turn up whether or not he ever comes. Six more wait at the ends of the story, and one of those is the only Mythic in the game.
- **A capital worth taking.** Red Stair takes the color of whoever holds it, and they decide what it is for.

[![Eighteen finds in six columns: River, Hills, Peaks, Coast, Ash and grass, and The whole basin. Each column has three](brand/Finds.webp)](files/docs/Water.md#what-came-loose)

What each of them does is in [the chapter](files/docs/Water.md#what-came-loose). The chapter keeps the endings to itself. [The design notes](files/design/Water.md) do not.

![](brand/Tide.svg)

## Build it

This is source, not a download. The ordinary game and its v1.4.0 packages do not have the expansion. `assemble` makes a new folder with the game and the expansion in it, and leaves your checkout as it is.

From the root of this repository, in PowerShell 7:

~~~powershell
./timelines/water/assemble.ps1 -Out ../Water
~~~

or in a shell:

~~~sh
sh timelines/water/assemble.sh ../Water
~~~

Then go to the new folder and build as [the game's instructions](../../BUILD.md) say. They name what you need beside it.

**Windows.** The game is then in `Water-Windows/Play`.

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

**Tailorbird OS**, as in [the guest build](../../tailorbird/README.md#build-from-source). The three saves are for Windows and Linux.

~~~powershell
cd ../Water
./tailorbird/build.ps1 -Tailorbird ../Tailorbird-OS -Humboldt ../Humboldt -Canary ../canary.exe -Out ../Water-Bird
./tailorbird/Play.ps1 -Folder ../Water-Bird
~~~

<details>
<summary>How the folder works, and Tailorbird in numbers</summary>

`files/` holds what the expansion adds or replaces, in the places it has in the game. `assemble` stops if one of the 26 files it replaces has changed in the game since. `main.sha256` lists them.

The expansion is a second checked program inside the game. On Tailorbird the system's own maker starts it, so the app list gives the game the right `programs`. The startup partition has 1.8 MB left. Under QEMU's emulation each call of the second program takes 0.2 to 0.6 seconds, and once an office has shut, the map makes one each time it is drawn.

</details>

## Your saves

Saves from v1.4.0 open in it. Keep a copy: a campaign that has been played on here should stay here.

[The Ash Interregnum](../ash/README.md) is another telling of the same fall, with its own game, its own god and its own saves. The two have not been tried together. Give each a folder, and do not open a save of one in the other.

## What nobody has done yet

No person has played a whole campaign with it, from 684 to 883. The computer has played hundreds. [What was tested, and what was not](files/checks/Water.md)

If you are the first, he would like to hear how it went. He will believe you.
