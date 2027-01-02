# The Ash Interregnum on Linux x86-64

> **A record of the separate Ash edition**, made before it shared a throne with The Water Sits Down. That edition is kept in [timelines/ash](../../timelines/ash/README.md), and the script named here is in it. For the joined game use [the Linux build](../../BUILD.md#native-assembly-and-check). [Trials of the joined game](../TheFall.md)

## Build from source

Use the matching game sources, [Humboldt 32e42db](https://github.com/KirtusJ/Humboldt/tree/32e42db79d6a222f8ee434e8cf417022855d6b6c), GNU binutils and the system SDL2 runtime. The example uses sibling game and Humboldt checkouts. Run these commands from the game source root. The output directory must be new.

~~~sh
chmod +x ../Humboldt/humboldt
sh checks/ash/linux.sh ../Humboldt ../Ash-check
python3 -B checks/ninth/check_labels.py ../Ash-check
~~~

The portable archive includes the same shell script as **rebuild.sh**. The recipe checks the art and catalog pack, weaves the Linux entry point, presses its text, then runs the stock **source/busiest.txt** pass. Like the Windows build, it applies **engine/ashprofile.txt** to two local translator stages. That profile allows a linked desktop HB03 of up to 393,216 bytes. It leaves the ordinary Humboldt installation alone. The Emperor receiver must accept the output before assembly.

## Exercise the executable

The build runs this check automatically. To repeat it, run from a writable directory containing the game. It creates or replaces **cinnabar-selftest.sav**.

~~~sh
SDL_VIDEODRIVER=dummy ./Cinnabar --self-test
~~~

The test sends keyboard and mouse events through the Linux SDL2 queue and reads back 1920 × 1080 frames. It closes the 200th winter, reloads the ledger, checks the night post and compares identical trips to Red Stair with and without six signatures. On seed 7608 the signed route gains eight supporters and takes Twin Rafts. The unsigned attempt must fail.

At the Ash desk it picks Dais in all three openings. It keeps the household at home while guarding the imperial seat. Under tribute it answers Sei at Chain Mouth, reads the reply, hides a household and attempts a second order. The second order must leave the saved state unchanged. It visits the roll, relic cabinet, weather and Five Roads in succession. Esc must return to the roll without changing the ledger. It checks the field notes, rewinds the timeline, advances two winters and reloads the entire ledger from disk, then puts the original winter 883 test ledger back.

~~~text
PASS Linux SDL2 mouse and key queue, 3 x 1920x1080 frame readback, pending decision on disk, annual account
PASS 200 closes, final ledger on disk, private letters, winter 883 atlas readback
PASS The Empire Below, SDL relay map, delivery, letter receipt, save restore
PASS The Common Table, wedding pot purchase, use and reload, People, back room and items frame readback, eight extra supporters and a landing at Twin Rafts
PASS The Ash Interregnum, all three Dais openings, separate seats, regency, tribute, witness, one writ, roll, relics, weather, roads, field notes, timeline, two winters and disk reload
~~~

## Build comparison

An offline QEMU 11.2 TCG guest ran Debian 12 with the amd64 6.1.0-50 kernel, GNU binutils 2.40 and SDL2 2.26.5. The guest rebuilt the entire game with Linux Humboldt. The application archive matched the one translated with Windows Humboldt. A second GNU assembly and link using the Windows-produced gate and bindings gave the same ELF. The dummy display checks do not cover a live desktop or compositor.

The label audit compares the pressed references with the original woven strings. A different toolchain may change the ELF digest.

~~~text
3743 lookups, 3189 strings in 200 banks. All byte identical.
Largest bank 5398 bytes. HB03 size 313120 bytes.
Text sequence SHA-256 9d4eeeee9bf0ff68fad1e3953d0c192542acc68726bcf27b231d0c650a114cd7

SHA-256
c46d212c687117673d7e6a50d1f8704cc7d43b10d8eab4fb70b05b285be525ec  game.pack
6ce6bae85e67a3d3599c55da8b027a8bfea876a6e89d14c4655de3374d0e1e05  app.arc
60dc6068fdee5aadacf8988c2de6f469315769d7bdb997c89d9dfe990fa3fdd4  Cinnabar
2841cc24da7c5e06105117a2f6ef1fd8f9780592e4940db993cb8498e60eef54  cinnabar-selftest.sav
~~~
