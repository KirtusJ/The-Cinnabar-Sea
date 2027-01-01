# Linux verification

The portable x86-64 executable was assembled and tested offline in QEMU 11.2 TCG. The isolated guest had no network adapter. It used the Debian 12 amd64 kernel 6.1.0-50, GNU binutils 2.40 and SDL2 2.26.5. The first build used the Windows Humboldt executable for translation. GNU as and ld ran in the Linux guest.

The second build ran the complete rebuild.sh under Linux. It reproduced the application archive, the ELF and the completed ledger byte for byte.

## Run the checks

From a writable game folder run the executable with the dummy SDL driver. This creates or replaces **cinnabar-selftest.sav** in the current directory.

~~~sh
SDL_VIDEODRIVER=dummy ./Cinnabar --self-test
~~~

The self-test reads SDL frame buffers at 1920 × 1080. A 200-winter run checks the standard campaign on disk. A second court opens the night post, delivers a letter and round-trips its state in memory. It buys the seventh pot at Reed Mile, attempts to use it twice and checks one payment, one increase of 12 rice and the restored ownership record. The last chapter starts in Peach Ford, visits People, the back room and Items, then carries six signatures to Red Stair. The test checks 80 supporters, a ledger round trip and Tao’s return to Twin Rafts.

~~~text
PASS Linux SDL2 mouse and key queue, 3 x 1920x1080 frame readback, pending decision on disk, annual account
PASS 200 closes, final ledger on disk, private letters, winter 883 atlas readback
PASS The Empire Below, SDL relay map, delivery, letter receipt, save restore
PASS The Common Table, wedding pot purchase, use and reload, People, back room and items frame readback, 80 support and a landing at Twin Rafts
~~~

## Reproduce the build

Use the matching expansion sources, GNU binutils, SDL2 and [Humboldt 32e42db](https://github.com/KirtusJ/Humboldt/tree/32e42db79d6a222f8ee434e8cf417022855d6b6c). From the game source root, point the shell at this bundle's rebuild script. The example assumes sibling folders for the extracted portable build and Humboldt. The output directory must be new.

~~~sh
chmod +x ../Humboldt/humboldt
sh ../Common-Table-Linux/rebuild.sh ../Humboldt ../Below-check
python3 -B checks/ninth/check_labels.py ../Below-check
~~~

The label audit compares each pressed string to its original in the woven application. Toolchain changes can affect the final ELF.

~~~text
Emperor check 1
2728 lookups, 2300 strings in 192 banks. All byte identical.
Largest bank 3635 bytes. HB03 size 259833 bytes.
Text sequence SHA-256 fe21a5791208cb61d4846b9b27f7407b2ea026bf03256411f795e9885232839c

SHA-256
6deaf0a4dc7d55e0ef80f4a642410e6927c89e4411ede63c975df8cd05b382b2  game.pack
b9530d8c23e8d4f23a966c967094fab7d895dfde67d9a5e26978d76a517c887b  app.arc
6594d709ba74aaa1b658ab001a4e7227b445aaa1a1e6c3e8cbbdf21994028aaf  Cinnabar
7faa1dd321ad68b832f468a1ca81a4436b7e193c85f4a417a1b2d87a1d9ff58e  cinnabar-selftest.sav
~~~
