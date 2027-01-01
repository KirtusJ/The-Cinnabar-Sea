# Linux verification

The portable x86-64 executable was assembled and tested offline in QEMU 11.2 TCG. The temporary guest used the Debian 12 amd64 kernel 6.1.0-50, GNU binutils 2.40 and SDL2 2.26.5. The first build used the Windows Humboldt executable for translation. GNU as and ld ran in the Linux guest.

The second build ran the complete rebuild.sh under Linux. It reproduced the application archive, the ELF and the completed ledger byte for byte.

## Run the checks

From a writable game folder run the executable with the dummy SDL driver. This creates or replaces **cinnabar-selftest.sav** in the current directory.

~~~sh
SDL_VIDEODRIVER=dummy ./Cinnabar --self-test
~~~

The three checks read back actual SDL frame buffers. The 200-winter run checks the standard campaign on disk. A separate game opens the night post, delivers a letter and round-trips the new state in memory.

~~~text
PASS Linux SDL2 mouse and key queue, 3 x 1920x1080 frame readback, pending decision on disk, annual account
PASS 200 closes, final ledger on disk, private letters, winter 883 atlas readback
PASS The Empire Below, SDL relay map, delivery, letter receipt, save restore
~~~

## Reproduce the build

Use the matching expansion sources, GNU binutils, SDL2 and [Humboldt 32e42db](https://github.com/KirtusJ/Humboldt/tree/32e42db79d6a222f8ee434e8cf417022855d6b6c). From the game source root, point the shell at this bundle's rebuild script. The example assumes Humboldt is beside the game checkout. The output directory must be new.

~~~sh
chmod +x ../Humboldt/humboldt
sh checks/below/linux.sh ../Humboldt ../Below-check
python3 -B checks/ninth/check_labels.py ../Below-check
~~~

The label audit compares each pressed string to its original in the woven application. Toolchain changes can affect the final ELF.

~~~text
Emperor check 1
2590 lookups, 2193 strings in 183 banks. All byte identical.
Largest bank 1361 bytes. HB03 size 252730 bytes.
Text sequence SHA-256 09e7628ff4abe99df65cefc2a9c8633715125bee8c646aca225c234a8a49ceb4

SHA-256
6f75769d49aae597e7b340935239fc42e9ed9b5a2168bc4391355bf95bd18a79  game.pack
3a46130e3416b784efd97d9a617d517ab13d70dd3d16c3fe7d8d0b0dc8e22ecb  app.arc
9d7047a07d53336c6ba4096151d0138169c01e03a71eda415b6e21dd3fcab4cf  Cinnabar
7faa1dd321ad68b832f468a1ca81a4436b7e193c85f4a417a1b2d87a1d9ff58e  cinnabar-selftest.sav
~~~
