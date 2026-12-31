# Courts of Smoke · Debian package review

**Result** — The amd64 package installed and ran on Debian 12.15. A player could save a pending decision, upgrade, purge the package, install it again and recover the campaign. The package uses the native Linux executable from [v1.3.0](https://github.com/KirtusJ/The-Cinnabar-Sea/releases/tag/v1.3.0).

[Install or rebuild](../packaging/debian/README.md) · [Package checksum](https://github.com/KirtusJ/The-Cinnabar-Sea/releases/download/v1.3.0/the-cinnabar-sea_1.3.0-1_amd64.deb.sha256)

## What was checked

A focused adversarial self-review of the request to package the Linux game and push the work to main. The starting release was `8efd095`. A disposable QEMU guest ran Debian amd64, dpkg 1.21.23 and SDL2 2.26.5. The tests used generated campaigns. No player saves went into the package.

| Question | Observation |
| --- | --- |
| Does packaging change the program? | The 32,107,072-byte installed executable compared byte for byte with the portable archive's executable. Its SHA-256 was `247e3cf2bf4b4990d5e121b947db000054d2f355d16364e2b9b2e1276d753926`. |
| Can a regular user build the package? | Two unprivileged builds in different output directories, one with a space, produced identical 4,840,980-byte packages. Passing an unrelated non-SDL executable failed before packaging. That check distinguishes a common wrong input. It does not authenticate the game. |
| Can a normal user launch from outside the game folder? | The desktop entry passed `desktop-file-validate`. GIO launched it from `/` under Xvfb. The window appeared at 1781 × 1001. Keyboard and mouse input began a game and saved Ledger 1. The CLI reopened the game. |
| Could another player see the save? | The launcher created the data directory with mode 0700 and the ledger with mode 0600. Another ordinary user could not read that ledger. The launcher leaves permissions of existing directories alone. |
| Do the fallback paths work? | A relative XDG path fell back to the user's home. A second account used an absolute path containing spaces and a non-ASCII character. An unwritable location and a missing home with no data path both stopped launch. |
| Does the installed game complete a campaign? | Under SDL's dummy video driver both accounts passed the event queue, frame readback, pending ruling, 200 winters, final ledger, letters and atlas checks. The manual save's hash stayed the same. |
| Can a campaign survive replacement? | APT upgraded a provisional `1.3.0-1~test1` fixture to `1.3.0-1`. The original manual save remained unchanged and the loaded copy compared equal. This exercised package replacement with the same game format. |
| Does removal leave player data alone? | A fresh guest installed the final local file with APT, saved, purged, verified the launcher, executable and desktop entry were gone, and reinstalled. Ledger 1 reopened and saved into Ledger 2. Both ledgers hashed to `57c4056ef50fe0c793c59e0492751207c849d6e334359aa55b8a4a13c4f27715`. `dpkg -V` and `apt-get check` passed. |

The final package SHA-256 is `c2adb6ee3c08f61088f5d800d6469c5bcd2f3d7d1fa1c53e05d668cf515fd42c`. The original Linux tarball and Windows and Tailorbird archives retain their own [checksums](../docs/Releases.md#published-archive-checksums).

## Boundaries

A preliminary APT invocation with `--no-download` failed to resolve the local path. The documented `apt install ./filename.deb` worked. The VM already had SDL2. Automatic retrieval of a missing SDL2 dependency was not tested.

Host storage interrupted early VM runs. The final install, launch, purge, reinstall and reload checks completed in a fresh session using a checksum-verified copy. Xvfb exercises an X11 display. This review did not cover a particular desktop shell's menu layout, native Wayland, other distributions, ARM or a distribution archive submission.
