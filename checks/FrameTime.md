# Frame times on Linux

## 1.1.1 map fix

The [three patch trials](frames-111.txt) cover the published build after the carrier hit rectangle and army nameplates changed. At 1920 × 1080, 2,424 of 2,520 warmed frames met budget (96.2%). Army frames met it 1,023 times in 1,080, caravans 706 in 720 and queued wheel movements 695 in 720. One army frame took 103.293 ms. The largest wheel miss had 37 microseconds in the input code, 20.760 ms drawing and 66.580 ms presenting. The system is sensitive to concurrent work. The [intermediate carrier-only build](frames-edge.txt) also produced outliers under load. These times cannot establish a 60 FPS lock.

Seed 743 initially produced an off-map clickable carrier at step 43. Unsigned packing of an empty clipped rectangle could make it wider than the map. Seeds 772 and 847 flagged army label conflicts. After clipping on both axes and reserving room for the zoom buttons, the same eight runs (743, 772, 847, 331, 682, 814, 883, 1905) passed 640 bursts and 3,200 commands with zero such conflicts. All five wheel checks matched the full redraw on 33 frames each.

## 1.1.0 measurements

Five successive trials of the release binary drew and presented **4,183 of 4,200 measured frames within 16.67 ms**. One camera frame took 93.958 ms. The measurements support a 60 Hz budget on this test setup with occasional misses. A sustained lock on a physical display remains unverified.

## What ran

Debian 12 x86-64 in QEMU with hardware virtualization on a Windows host. Xvfb supplied a 1920 × 1080 X11 screen. The renderer and the window both reported 1920 × 1080. There was no desktop compositor, physical refresh or vsync in the experiment. A separate Canary compiler rebuild ran in the same guest during the series. Wall time includes the effects of scheduling. The measurements cannot identify the time a physical display would show a frame.

The [unabridged output](frames-1080.txt) identifies the measured executable by its SHA-256. Each trial starts one process for the army and caravan sweeps and another for wheel events. Both use thirty warm-up frames per series. The deadline is tested using integer microseconds times sixty. The columns below give median and 95th percentile ranges across the five trials.

| Test | Samples within budget | Median ms | p95 ms | Maximum ms |
|---|---:|---:|---:|---:|
| Standing army | 1,793 / 1,800 | 9.05–9.17 | 10.53–11.05 | 93.96 |
| Caravans | 1,192 / 1,200 | 9.54–9.74 | 14.50–15.01 | 28.61 |
| SDL wheel | 1,198 / 1,200 | 9.05–9.55 | 10.41–11.44 | 23.07 |

The first two sweeps jump between lens settings. They alternate directions around changing pointer locations, inject pans and return to the contested districts. They time the operation, hit testing, repaint and SDL presentation. The wheel trial injects motion and wheel events through SDL, processes them through the production interpolator and draws the resulting view. There is no sleep between these events. It measures work per frame under continuous input. Neither procedure includes cold startup, first-time model preparation, game turns, game loads, the eight fixed globe turns or the time between events in normal use.

Run `./Cinnabar --camera-test` and `./Cinnabar --wheel-test` on a fresh 1920 × 1080 desktop. Repeat five times. [The driver](../source/race.txt) and [input path](../source/app.txt) include the actual clocks.

## What changed

The original 1440 × 900 studio control took 128–152 ms per zoom frame in a six-frame probe. That probe used a different host path, so the results do not establish a speed ratio. A first Linux 1080p path still had a 234 ms outlier. Three steps made the difference.

1. Cache the depth-rendered planet at a fixed orientation, with material indices for recoloring. Change the viewport and focal length at every detent. Cache the figures in trimmed views derived from the Blender meshes. A changed orientation starts another projection. Deep zoom can expose the sampling limit of the cached plane.
2. Keep a fixed 1920 × 1080 surface. When only the map changes, recalculate its projected hits and reuse the stable parts of the interface. In native mode send only the viewport to SDL. [SDL window surfaces](https://wiki.libsdl.org/SDL2/SDL_GetWindowSurface) are acquired again after resizes. A [rectangle update](https://wiki.libsdl.org/SDL2/SDL_UpdateWindowSurfaceRects) can still lead to a larger transfer.
3. Queue detents against a destination and ease toward it for about a tenth of a second. Reverse from the current view. A drag, keyboard command or petition interrupts the movement.

An earlier wheel sample hit **108.436 ms** once. That build collected no component clocks for that frame. In the release run wheel misses at positions 87 and 175 took 35 and 37 microseconds of input, 7.235 and 8.982 ms of drawing and 12.520 and 14.047 ms to present. The fifth army sweep instead peaked at 91.066 ms in the drawing interval. We have no evidence isolating the earlier hitch to a single function. No 100 ms frame recurred in the five release trials.

## Screen fit and play

F11 selects a borderless window on the active display. The same fit rectangle maps pixels and mouse input. On a 1280 × 800 X server a 1228 × 690 window at (26,55) filled the screen, accepted a click on the opening button, displayed the petition and returned to the same bounds. At 1920 × 1080 a separate live run sent 38 wheel clicks in three bursts with direction changes, dragged the map, visited a carrier, wrote a 40 KiB ledger and restored the original window. Tests on real mixed-DPI monitors and a Wayland compositor are still needed. [Map trials](MapTrials.md) cover district selection, label collisions and projection drift.
