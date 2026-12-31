# Interface playtest

Seed 684, 1440 x 900. Tested production Heliograph frames via the compiled playtypography entry point. This records findings before subsequent edits. No gameplay files changed.

- The audit clicked through all 15 opening courts and 57 district pages, and measured their typesetting and all 112 dispatch texts with the production compositor. No overflow there. Three 200-year runs as Yun, Tao and Ami produced 566 same-year log rows, each at most 498 px wide.
- Yun, feed border posts, Treaties, Tao, Grant freedom. The initial hover omitted 5 lost authority and 16 lost regard. The order repeated the previous ruling as feedback. Close tolls omitted 18 lost regard. Corrected text and toast logic were observed later in source.
- Yun at year 713 after choosing the first option throughout. An Empty Cushion omitted a loss of 11 imperial authority. With the escort selected and 250 silver, Sell rice consumed 26 rice and one seal for no gain. Its receipt reported +16 silver.
- Tao at year 684 displayed THE LAST 1 ENTRIES. With the first option throughout, 694 showed Battle in 1 accounts and the final screen showed 1 public promises.
- Five zoom-in taps on the opening map left Sour Lake partially hidden under All. Four taps placed Dais under the minus control. At minimum zoom, one Right press produced a Tao and Yun banner intersection.
- Confirm and cancel, almanac, sailing, dispatch, court, treaties and final review screens rendered. No crashes or safety issues observed. No OS save or window actions exercised.

Build from the Mandate root. Use =zoom, =rotate, =1,timeline, =3,1,timeline or =2,1,timeline in place of =audit for additional checks. Use =1,y29,601,304 with --output work/playtypography.bmp for the capped sale screenshot. Numbers refer to visible controls. Every tap uses the current frame's hit test.

    tool/Humboldt/humboldt.exe run game/source/weave.txt =playtypography --read game/source --output work/playtypographycapture.txt
    tool/Heliograph/bin/helio.exe run work/playtypographycapture.txt work/game.pack =audit --allow functions --steps 180000000000 --memory 1000000000
