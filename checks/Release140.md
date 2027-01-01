# The Whole Sea · v1.4.0 package review

**Result** — All five packages hold the game built from this source. Each was installed or started on its own system and played before release. Upgrading from v1.3.0 kept the saves.

[Downloads](../docs/Releases.md) · [How the game itself was checked](Whole.md) · [Package the MSI](../packaging/windows/README.md) · [Package for Debian](../packaging/debian/README.md)

## The games

| System | SHA-256 of the program | Check |
| --- | --- | --- |
| Windows x64 | `fa617761d4137d4c104eca739e4bc47963a2aa10c80dda835ae000d05e1c12ab` | `windows/verify.ps1` on a fresh build. Window, keys, mouse, pending save, 200 winters and the final atlas |
| Linux x86-64 | `93df6d39bacf5742aba4048c2f500dcd839eb17a72f152a637ce4578ae46ed4b` | `--self-test` on Debian 12 with the dummy video driver. 200 winters, the night post and the common table |
| Tailorbird OS disk | `4bb93e7fc3c0fdd089ac62b911171f2dfbd11b8dc57696a8814a579ee37dcc53` | A separate self-testing disk from the same source played 200 winters and all its chapters |

## The packages

| Package | What was done | Result |
| --- | --- | --- |
| Windows MSI | Installed the real v1.3.0 game, played, upgraded to v1.4.0, tried to go back, repaired, removed | The new version took the same folder. Two saves were unchanged byte for byte. Going back was refused with a message. Removal left only saves |
| Windows ZIP | Compared with the MSI contents | Same program and guides |
| Debian package | Built twice as a normal user. Installed the published v1.3.0 package, played, upgraded, purged and installed again | Both builds were identical. Two saves were unchanged and still there after a purge |
| Linux tar.gz | Extracted and ran the self-test | Passed |
| Tailorbird ZIP | Prepared with `Play.ps1`, booted in QEMU, opened from the bird menu, saved with a letter unanswered, shut down, restarted and loaded | The same letter was waiting. The system part is 60,647,424 bytes and fits the startup partition |

A campaign of Hei from before the packs, which v1.3.0 also opens, was read and written back by the new Windows game at 694 and at 744. The 744 court opened with its map, house book and dragons. Every package was searched for private folder names. None were found.

## Boundaries

The MSI upgrade was tested with the same installer under a separate name and identity, because the test computer had v1.3.0 in use. The real MSI was unpacked and its version, upgrade family and files were compared with v1.3.0. The setup windows were not clicked through again. Tailorbird ran in QEMU only. Other Windows versions and Linux distributions were not tried. The Windows downloads are unsigned.
