# The Empty Address

**Letters from The Empire Below** is a standalone reading companion for The Cinnabar Sea. Save [The-Empty-Address.html](The-Empty-Address.html) and open it locally in a modern browser with JavaScript enabled. There is no installation, web server or network connection to set up.

## A letter for Bench Seven

Start with Fen, who needs an address for a daughter born on a boat. **Deliver sealed** sends the letter on in confidence. **Sell to a broker** lets somebody trade the information it contains. Each letter opens one result and leaves a mark in the row below the desk. Recipient names, correspondence and the two possible outcomes come from the game’s own catalogue.

- **Route book** takes you to any of twelve towns. A town’s second letter opens when you settle its first. **Next letter** makes one complete circuit before returning for the second round. The two ticket rows give direct access to any unlocked letter.
- Select the picture to see four views of the Red Stair sorting office made in Blender. All four images show the capital. The station and the letter identify the destination.
- Settle all 24 letters to reach **Last collection**. The reading has seven possible closing stories. Select **Print this stamp album** to keep the ending and each station’s marks on paper or as a PDF. **Read again** clears the desk after confirmation.
- This companion leaves the campaign clock, postage costs, interception and politics to the native game. Its reading order, closing stories and stamp album belong to the companion. Decisions last until you start over, reload or close the page.

## Open ledger

Choose a local 57,344-byte SEA684.G campaign with the night post commissioned. Confirm the preview before replacing your reading. The route book shows current station holders. Filed outcomes stay fixed for this reading. All unanswered letters remain available to explore.

The reader samples the permanent archive for up to 24 decisions. The 20 most recent courier receipts can supply individual winter dates. A choice without a surviving date is marked **Campaign archive**. Early test saves without the archive use surviving receipts alone. No missing decision is inferred.

The file is read locally. No ledger is written or uploaded. The reader checks the file tag, size, checksum and relevant postal data. Only the game can establish whether the whole campaign can resume.

## Rebuild

Use Python 3.10 or later. The scripts use the standard library. The folder art/below/Art contains **stair.png**, **boat.png**, **post.png** and **market.png**. The reference build takes the four 600 × 400 Blender game plates. From this folder run the following, adjusting the two paths to match your checkout.

~~~powershell
python -B pack.py --game ../.. --art ../../art/below/Art --output The-Empty-Address.html
~~~

**pack.py** reads the district table and letters, the native route graph, the 15 court names, Cinzel and Lato with both SIL Open Font Licenses, and the four images. **shell.html**, **style.css**, **engrave.js** and **reader.js** form the desk. The finished page embeds everything. The type licenses are under the question mark in the reader.

## Check

Supply the matching compiled **book** from the game build, the game's Humboldt executable and a current Chromium browser. On Windows the verifier looks for Chrome under Program Files. Pass **--browser** to specify another Chromium executable. The directory containing these scripts needs space for a temporary build and a clean headless browser profile.

~~~powershell
python -B verify.py --game ../.. --book ../../../build/book --humboldt "$HOME/Humboldt/humboldt.exe" --page The-Empty-Address.html --output checks-local.json
~~~

**postmark.txt** plays a synthetic Yun campaign through 200 winters and checks native save reloads. Its expected letter choices, surviving dates and district holders come directly from the game. **check.js** runs in a temporary instrumented copy of the generated page. It compares the browser’s results against ten active snapshots, checks inactive and damaged cases and exercises the file picker. The optional **--extra** flag tests additional generated campaigns locally.

**Checks.json** records the browser trial. It includes both answers for all 24 letters, seven endings, all 12 station links, four gallery views and 735 geometry checks at 15 viewport widths. The layout checks measure overflow and overlap. They do not substitute for testing on a physical phone. The additional completed Yun ledger had 18 deliveries and six sales. No receipt dates survived for those decisions, yet the archive retained all 24 outcomes.
