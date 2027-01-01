# The Cinnabar Sea for Debian

**Courts of Smoke · 1.3.0-1 · amd64**

This package installs the same Linux game as the v1.3.0 tarball. It adds a launcher, a games menu entry with the court seal, an offline guide and a manual page. You can start it from any working directory.

## Install and play

Download [the-cinnabar-sea_1.3.0-1_amd64.deb](https://github.com/KirtusJ/The-Cinnabar-Sea/releases/download/v1.3.0/the-cinnabar-sea_1.3.0-1_amd64.deb) and [its SHA-256 file](https://github.com/KirtusJ/The-Cinnabar-Sea/releases/download/v1.3.0/the-cinnabar-sea_1.3.0-1_amd64.deb.sha256) into one folder. From that folder run

~~~sh
sha256sum -c the-cinnabar-sea_1.3.0-1_amd64.deb.sha256
sudo apt install ./the-cinnabar-sea_1.3.0-1_amd64.deb
~~~

Open **The Cinnabar Sea** in the games menu or run `the-cinnabar-sea` as your normal user. APT resolves SDL2 from your configured repositories. The package adds no repositories or background services. For help, run `man 6 the-cinnabar-sea` or `zless /usr/share/doc/the-cinnabar-sea/PLAY.md.gz`.

## Keep your ledgers

Press **S** to save and wait for confirmation. The installed game stores the three manual slots and the decade ledger under `~/.local/share/the-cinnabar-sea/` by default. It uses `$XDG_DATA_HOME/the-cinnabar-sea/` if you set an absolute [XDG data path](https://specifications.freedesktop.org/basedir/latest/). An inaccessible destination stops launch.

The portable version saves in its working directory. To bring over a campaign, start the installed game once, close both games, back up both directories and copy the chosen `Cinnabar-*.sav` files to unoccupied slots. Launch the installed game and press **S** to load. [Save formats](../../PLAY.md#keeping-a-game)

Use `sudo apt remove the-cinnabar-sea` to uninstall. User saves remain in the account's data directory. For a later release, download its new package and install that local file with APT.

## Build the package

From the repository root on Debian 12 amd64, first [build the released source at 04b76ca](https://github.com/KirtusJ/The-Cinnabar-Sea/blob/04b76ca5a2e0fc931be5a5f9c7bfb00b4f146fa5/BUILD.md#native-assembly-and-check) or extract the [v1.3.0 Linux tarball](https://github.com/KirtusJ/The-Cinnabar-Sea/releases/download/v1.3.0/The-Cinnabar-Sea-linux-x86_64.tar.gz). Use the packaging files from the same revision. The new world boss on main belongs to a later source build.

Use a normal account with Debian's standard shell tools, binutils and dpkg. Install `desktop-file-utils` to enable desktop entry validation at build time. Pick the command that matches the executable you have.

~~~sh
# Local build in build/Cinnabar
sh packaging/debian/build.sh

# Extracted release in The-Cinnabar-Sea/
sh packaging/debian/build.sh The-Cinnabar-Sea/Cinnabar build
~~~

The script stages only the executable, launcher, desktop files, manual and credits. [dpkg-deb](https://manpages.debian.org/bookworm/dpkg/dpkg-deb.1.en.html) sets root ownership in the archive. The default timestamp is pinned for reproducible builds. The result and its checksum are written under `build/` unless you specify a different output directory as the second argument.

## Check the installation

~~~sh
dpkg-query -W the-cinnabar-sea
dpkg -V the-cinnabar-sea
SDL_VIDEODRIVER=dummy the-cinnabar-sea --self-test
~~~

The diagnostic writes `cinnabar-selftest.sav` and exercises the campaign through winter 883. [Package review](../../checks/Debian.md)
