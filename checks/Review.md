# What held up

## Focused adversarial claim review

The question was whether fifteen distinct houses can play a full, consequential two-century campaign in a modeled world, delivered as a native, offline Linux game using the Emperor family. This review covers the first edition. It checks the rules, produced assets, timestamps, render path, inputs, persistence and delivery. Its claims about enjoyment and narrative quality are deliberately limited.

**Finding — supported in scope.** The submitted build contains the world, fifteen opening seats, four sets of field castings, and the annual simulation and UI. The test histories and executable agree on the exact cutoff. A rival can inherit the imperial seat. This is a working game under the tested Linux conditions. It is possible to complete a game, remain a subject, secede, unite houses, outlive a capital or lose a dynasty. Several early attempts failed. Their records remain here.

**Unresolved.** Whether this tells better stories than the reference games needs human players and comparative evidence. The simulations do not answer that question. The game is silent, and the figures are posed pieces with travel represented between accounts. There is no continuous battle animation or tactical battlefield. A caller cannot infer a target frame rate or universal Linux compatibility from this review.

## Attempts to break the result

| Question | Adverse check and finding |
| --- | --- |
| Does Yun survive by decree? | In [the first twelve histories](04-Loss.txt), Yun died every time. After revising income, defensive support, warning time and the cost of union, it held the seat in 75 of 96 observer histories and won 25. All observer throne changes came after 783. The opening still strongly favors holding the center. No automatic collapse is scheduled. |
| Can the other courts compete? | Thirteen of fifteen won at least one observer campaign. Miro and Ami won under active mixed play. Hei was unusually vulnerable in the hands of the AI. The crude rebellion and continuous mustering policy never won in 120 tries. These are tests of specific policies, with no estimate of human success. See [Census](Census.md). |
| Is imperial law legible? | Inspect the [opening](../docs/plates/Opening.png) and the [five legal states](../design/Covenant.md). A special succession invalidated an outgoing patent after it was offered. Imperial mail now resolves before delivery to the human player. A fixture forces the same change of authority. All 1,256 proposals in the retest were valid at delivery. |
| Does history preserve causes? | A [Miro campaign](Playmariner.md) sent a ward to a court that later vanished. The date of its capture and the ward's return are separate entries. The census checked the private records of 12,514 rulings and 179 sightings. Original sender details survive a succession. The news roll has 160 entries. The separate household book keeps every answered letter. |
| Is a year ever skipped or doubled? | 456 campaigns yielded 91,656 political snapshots including each opening. The checks match actual owners and settlement results, cover 63,038 battles, and reject a further turn. A row's closing date had once followed the spring counter. Winter 874 in the Miro replay exposed the discrepancy. Both the chronicle and atlas now date it to 874. The counter reaching 884 is a stop condition. There is no 884 harvest. |
| Does the program restore play? | All 1,824 end-of-age ledgers survived in-memory round trips. Repeated reloads on seed 413 matched all 3,000 corresponding closes across the fifteen player seats. The actual Linux program separately reopened a pending decision and a completed game from disk. |
| Do the casts fit? | [Gallery checks](Playsculptor.md) caught contact with the lower frame in 201 views. Changed lens and placement. All 1,440 sampled views then cleared the edge. The three edited scenes opened in Blender 4.5.9 LTS with automatic scripts disabled. The miniature shells are designed to intersect at joints. |
| Can I reach small districts? | [Camera tests](Playbasin.md) and [typography tests](Playtypography.md) include moving, zooming, repeated taps and label checks. The final center test hit all 57 districts with a maximum center error of six pixels per axis. A sequence of 128 inputs restored the home view with no campaign change. At distant zoom, a banner can still cover a small marker. Zoom or use the district arrows. |

## Native desktop check

The game payload was built on Debian 12 amd64 under QEMU from a clean export at `6645e55` and pinned upstream binaries, using [the build procedure](../BUILD.md). The first X11 trial reached an LLVM abort when the emulated display tried to use a graphics driver. The final application requests [SDL's software renderer](https://wiki.libsdl.org/SDL2/SDL_RendererFlags) and disables [framebuffer acceleration](https://wiki.libsdl.org/SDL2/SDL_HINT_FRAMEBUFFER_ACCELERATION). Heliograph handles the three-dimensional rendering.

On a 1600 × 1040 Xvfb display with the final binary and the X11 video driver, the game opened at 1440 × 900. The test used OS key and pointer input to choose Yun, answer the grain warrant, save in slot one, inspect a moving model, stop rotation and quit through the confirmation panel. We inspected captured X11 windows, the 32,768-byte file, the process exit and the earlier crash log. These two frames are reduced from the 1600 × 1040 screen.

| Manual save under X11 | Stopped gallery under X11 |
| --- | --- |
| ![Yun in the first ledger](x11-save.png) | ![Side view of a standing Yun guard](x11-gallery.png) |

The extracted release executed `SDL_VIDEODRIVER=dummy ./Cinnabar --self-test`. It matched all pixels in four readbacks, including a winter 883 atlas after loading the finished save. The ELF SHA-256 was `3701aa713e17f876d411dd68d6d880bee92038b09ef6f2180b7bd44a2ccc86e0`.

A short timing run of [frames.txt](../source/frames.txt) using the native Heliograph development command on the Windows build host measured 113–184 ms for the six zoom frames, 124–155 ms for seven rotations and 9–10 ms for four subsequent redraws reusing terrain. The output canvas was 1440 × 900. Times include drawing and composition and exclude window presentation. Large camera changes can feel stepped. Linux desktop speed on physical hardware, Wayland and long sessions with a human player remain unmeasured.

## Scope and access

One focused ACR review, G1 commission, G5 adverse checks and G6 scoped findings. Tool-assisted access to acr.core 1.0, SHA-256 `39efd83b4122545455124f20420f212590a06064f391b259e93ea968449e6b7f`, and the Astra 1.0.0 strategy. External sources were inspected for [history and geography](../docs/Sources.md), [art direction](../docs/Pandaria.md) and [platform behavior](../docs/Technical.md). Tests were executed against inspectable sources and artifacts. The ten collaborators were AI subagents working in the same workspace. Their playtests were scripted, with some choices made after inspecting rendered frames. No independent human panel, formal verification, security review or certification is implied.

The [Lattice board](Board.md) tracks the dependencies between design, code, art, checks and delivery. Its numerical outputs show change and reach. The explanations and test reports tell you which consequences were actually checked.
