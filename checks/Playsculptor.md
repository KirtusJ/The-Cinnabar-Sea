# The imperial collection

Tested seed 684 at 1440 x 900 with the native Heliograph renderer, the linked production interface and the packed meshes. The driver enters through the Gallery button, the portrait and the G key. Each click uses a live hit target and triggers a fresh repaint. It uses the Left and Right keys and on-screen arrows to move the specimen. Space, Stop and the plate itself toggle rotation. These checks run headless. They do not measure desktop timing or operating system event delivery.

## Findings and retest

The first run found 201 frame contacts among 1,440 views. Every city reached the lower edge at some angle. White Bowl in Dais did so at all sixteen keyboard positions. The expedition junk touched the frame at the stern at yaw 5912 and 6424 under each of the fifteen flags. To reproduce one city case, select Yun, open Gallery, stop rotation, choose Home city and press Right twice.

The revised camera raises the city bases, keeps Red Stair at its original scale and reduces the other buildings and ship. A full repeat found zero frame contacts. The lowest and highest occupied plate rows were 530 and 16 respectively, counting from zero at the top. Every view painted at least 353 distinct rows.

| Specimen | Native views | Side clearance | Top clearance | Bottom clearance |
| --- | ---: | ---: | ---: | ---: |
| Sluices guards | 240 | 538 | 739 | 309 |
| Soundings guards | 240 | 709 | 1283 | 309 |
| Kilns guards | 240 | 839 | 246 | 309 |
| Free Charts guards | 240 | 294 | 283 | 309 |
| Home cities | 240 | 767 | 472 | 407 |
| Expedition junk | 240 | 655 | 559 | 395 |

Clearances are conservative lower bounds in sixteenths of a pixel from the edges of the 562 x 557 plate. The narrowest is over 15 pixels. The gilt circles sit behind the objects and can pass under the outline of a boot, pennon or foundation.

The test reads depth at all four plate edges after each of sixteen keyboard stops on each exhibit. It also bounds intermediate poses from the actual packed coordinates, camera scale, tilt, translation and focal length. Across all 8,192 yaw entries the paired sine and cosine vector has length at most 16,385. Multiplying each vertex's horizontal radius by that bound and rounding outward gives safe limits on rotated X and Z. The nearest possible depth bounds perspective magnification. The projection check examined 1,218,936 packed vertex records across 60 guard figures, 15 cities and the ship. House colors reuse the ship mesh.

## Inspection and controls

The inspection covered the front views of all 90 exhibits and full sets of sixteen views for the Nar surveyor, White Bowl and the expedition junk. The guards face the viewer at entry. The Nar spyglass, back pleats and forked pennon read from different directions. All three sails remain present on both sides of the ship. At the end of each revolution the native color and depth buffers matched their starting bytes. Changing houses changed the rendered plate, including the ship's flag.

The initial Orun equipment line described a pole arm on a bow carrier. The Kilns captions also referred to features obscured or replaced by armor. The revised text fits the kit. No caption overran the right margin. The last painted body and note rows were 462 and 585 against following sections at 519 and 630.

A separate 200-year Tao run opened the collection at the start and end of all four periods. It selected the right clothes in 684, 733, 734, 783, 784, 833, 834 and 883. Changing period inside the collection and closing it preserved the saved game bytes each time. The run reached the end review after the account of 883.

## Reproduce

From the Mandate workspace, run the linker and one test mode. Each test exits nonzero on failure.

    tool/Humboldt/humboldt.exe run game/source/weave.txt =playsculptor --read game/source --output work/playsculptor.txt
    tool/Heliograph/bin/helio.exe run work/playsculptor.txt work/game.pack =tour --allow functions --steps 15000000000 --memory 1000000000

Use =lens for bounds by stand, =campaign for campaign entry and =years for the period boundaries. Use =60,2 with --output work/playsculptor.bmp for the Red Stair reproduction. The first number selects one of the 90 views in table order, beginning at zero. The second counts turns to the right. For sequential BMP frames, =p4 emits the fifteen cities and =75,spin emits the sixteen poses of the first junk.
