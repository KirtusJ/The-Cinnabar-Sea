# Engineering references

## The Empty Chair · v1.5.0

Two programs share one file, and on Tailorbird OS three. [How they were joined](../design/Two-falls.md) · [Sizes](../checks/TheFall.md) · [Packages](../checks/Release150.md)

## The Whole Sea · v1.4.0

The [current build](../BUILD.md#the-common-table) includes The Common Table and The Ninth Mouth. Campaigns still occupy 57,344 bytes. The [night post](../source/veins.txt), [households](../source/hearth.txt), [jobs](../source/satchel.txt) and [inventory](../source/treasure.txt) use reserved space. Keep a backup when changing versions. [Postal trials](../checks/Below.md) · [Households and platform results](../checks/CommonTable.md) · [Lattice records](../checks/Board.md#the-empire-below)

## Courts of Smoke · v1.3.0

The [release catalogue](Releases.md) lists the builds. See [build instructions](../BUILD.md) for the entry points and [desktop verification](../DesktopPorts.md) for the Windows and Tailorbird tests. The versioned notes below describe earlier releases.

All three builds write 56 KiB `SEA684.G` ledgers. The [reader](../source/folio.txt) also accepts 32 KiB D and 40 KiB E or F records. A manual save after import writes the new format. The [player guide](../PLAY.md#keeping-a-game) gives the storage location for each platform.

The Linux host is the native [Heliograph desktop gate](https://github.com/KirtusJ/Heliograph/tree/9f23e957115ab62ccad3d6a9b1d0d10e38eb2e33/desktop), paired with [Humboldt 0.6.0](https://github.com/KirtusJ/Humboldt/tree/32e42db79d6a222f8ee434e8cf417022855d6b6c). The [Canary renderer](https://github.com/KirtusJ/Heliograph/blob/9f23e957115ab62ccad3d6a9b1d0d10e38eb2e33/core/README.md) transforms signed positions and normals into a 16-subpixel projection with a shared depth buffer. The renderer binary and Linux binding command match the distribution build log. The studio control rendered a jade knot at yaw 128 in a 640 by 360 target before game work began.

Relevant offline formats and platform operations

- [Blender 4.5 Wavefront interchange](https://docs.blender.org/manual/en/4.5/files/import_export/obj.html) and [editing normals](https://docs.blender.org/manual/en/latest/modeling/meshes/editing/mesh/normals.html)
- [Mapping character codes](https://learn.microsoft.com/en-us/typography/opentype/otspec184/cmap), [glyph locations](https://learn.microsoft.com/en-gb/typography/opentype/spec/loca) and [outlines](https://learn.microsoft.com/en-us/typography/opentype/spec/glyf)
- [SDL2 logical viewport](https://wiki.libsdl.org/SDL2/SDL_RenderSetLogicalSize), [file operations](https://wiki.libsdl.org/SDL2/SDL_RWFromFile) and [write counts](https://wiki.libsdl.org/SDL2/SDL_RWwrite)
- [Debian 12 amd64 nocloud image and checksums](https://cloud.debian.org/images/cloud/bookworm/latest/) for a local QEMU guest, separate from the distributed program.

## Roads and Regiments

The 29 original renderer functions are extended in [lens.txt](../engine/lens.txt) with seven more. The 3072-square depth pass separates the material coordinate from its dye. The application can change a charter or map mode and recolor the relief. It keeps the RGB frame and the exact index surface in the same coordinate system for picking. [Silk](../source/silk.txt) holds the projection and cast caches. [Follow](../source/follow.txt) interpolates focal length and principal point while the wheel is in motion.

At 1920 × 1080 the desktop uses a borrowed [source surface](https://wiki.libsdl.org/SDL2/SDL_CreateRGBSurfaceWithFormatFrom), [window surface](https://wiki.libsdl.org/SDL2/SDL_GetWindowSurface) and [partial updates](https://wiki.libsdl.org/SDL2/SDL_UpdateWindowSurfaceRects). On any other geometry the game fits a 16 to 9 image inside the client area. The same rectangle transforms pointer coordinates. The F11 path records actual window bounds before moving a borderless window over its current display. See [timings and caveats](../checks/FrameTime.md).

The [assembly guide](../BUILD.md) reproduces the game with the stored 12,096-byte table. A second pass used the pinned Canary sources to rebuild Canary on Debian and recompile the module. Both the module and its bound table compared byte for byte. The earlier Linux game from that clean source archive was identical to the separately prepared build at SHA-256 `412974c51a257254fb23220c519744f2755ad03964dd61daf79b365a880bacd6`.

The 40 KiB ledger uses the first 32 KiB for the old calendar, courts, districts and letter archive. At byte 32768 an 8192-byte register stores the local hearings, carrier accounts, formations, signals, field letters and recent engagements. Company memories start at offset 2600 within this register, and the player's four power tables occupy offsets 3800 through 3959. Loading a First Edition D ledger creates starting supply and army records. It cannot restore pre-upgrade detail the original game never recorded.

### Banners at Supper

The game now writes SEA684.F. Keep the previous save in another slot if you plan to run an older release. Reading a D (32 KiB) or E (40 KiB) ledger upgrades it in memory. E migration checks existing orders against present owners and routes. The court's existing army remains the regular command.

All offsets below are relative to the start of the extended register.

| Bytes | Use |
|---|---|
| 4096–6495 | 30 sponsored commands. Each 80-byte record has room for orders and a company roll. |
| 6500–6579 | Local defense when no standing unit can answer. |
| 6600–6614 | Current command per court, scoped around each operation. The old treaty request and expiry fields stay intact. |
| 6620 onward | Recent service by formation. |
| 6700–6759 | Four battle entries per court. Each byte records attacker plus four times defender. |
| 7000 onward | The table's guest memory. |

[The formation module](../source/banners.txt) resolves the sponsor, payroll and selected formation. [Companies](../source/companies.txt) applies field orders. [Marches](../source/marches.txt) resolves contact and records the two formations. [Council](../source/council.txt) chooses AI orders. [Gestures](../source/gestures.txt) translates pointer coordinates and tracks which control received the press. [Ribbons](../source/ribbons.txt) draws the controls. [Banquet](../source/banquet.txt) applies a choice and remembers it, while [Supper](../source/supper.txt) stages it.

The [measured executable](../checks/frames-120.txt) has SHA-256 `4a11716c14c6207b357f8bfbe7f9dd96ac990fac8eabc610de3b19dc2849785d`. See the [release review](../checks/SupperReview.md) for the test setup.
