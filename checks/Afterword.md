# After the first edition

The anonymous GitHub download of [v1.0.0](https://github.com/KirtusJ/Panda-Universalis/releases/tag/v1.0.0) matched the locally tested 8,128,833-byte archive and its SHA-256 file. The repository and release tag both pointed at `aa7ba4f` at publication. These additional checks use that build. The follow-up report changes no application code.

## A thousand more campaigns

We ran [the same census](Census.md) on 1,000 further observer seeds, 201–1200 inclusive. This is separate from the original 96 observer and 360 scripted player runs. A preliminary look at 201–296 is included within the 1,000. Each run closed exactly 200 accounts. See the [raw cohort output](observer-1000.txt).

| Through winter | Yun held Red Stair | Yun survived | Campaigns with a seat change | Transfers |
| --- | ---: | ---: | ---: | ---: |
| 733 | 1,000 | 1,000 | 0 | 0 |
| 783 | 968 | 988 | 33 | 36 |
| 833 | 837 | 938 | 171 | 200 |
| 883 | 773 | 917 | 241 | 294 |

All fifteen courts won on legacy at least once. Yun won 214 times. Orun won 154 and Lin won 119. Miro won eight times without once holding Red Stair at the end. Hei survived only 165 times. The large differences in difficulty are real. These are observed frequencies under the computer policy.

In the initial cohort every seat change came after 783. In the wider cohort the second age already saw 36 transfers. Those two results qualify each other. The imperial defense in the opening age remains very strong. The player-driven [Hei replay](Playbasin.md) offers a counterexample to any suggestion that the throne is protected by a calendar rule.

Reproduce after the [build](../BUILD.md) from the repository root.

~~~sh
../Humboldt/humboldt run source/weave.txt =census --read source --output build/census.txt
../Humboldt/humboldt run build/census.txt build/book =201 =1000 =0 --steps 480000000000 --memory 1000000000
~~~

## Smaller displays

In Xvfb at 1280 × 800 the released game opened a 1155 × 721 window. A scaled mouse click reopened the ledger saved at 1440 × 900. We sent wheel and drag input, returned home, advanced a year, answered the next petition and opened the private book. Both dated rulings were present.

| Loaded at the smaller size | A second ruling |
| --- | --- |
| ![Yun reopened from the large display](small-load.png) | ![The book in spring 685](small-book.png) |

**Full-screen limitation.** With no window manager running on that virtual display, F11 left the atlas [cropped on the right and bottom](small-fullscreen.png). A separate run [resized the window to 1280 × 800 at the display origin](small-resized.png) and showed the entire atlas. Use windowed mode on such a display. Full-screen behavior with a conventional Linux window manager or Wayland has not been established.
