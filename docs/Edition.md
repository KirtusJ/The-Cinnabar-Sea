# Where The Ash Interregnum came from

> **How things stood before v1.5.0**, when Ash was [a folder of its own](../timelines/ash/README.md). It now shares the game, and one throne, with The Water Sits Down. Codex had proposed below to record a single choice before either story takes the seat. [That is how it was done](../design/Two-falls.md).

[Catalogue](../README.md) · [Campaign guide](AshInterregnum.md) · [Implementation](../source/ash.txt) · [Opening tests](../source/playashentry.txt)

**The Ash Interregnum** is the Nacre timeline of *The Cinnabar Sea*. Its catalogue key is **ash-interregnum**. This edition starts from the game at [8b6326d](https://github.com/KirtusJ/The-Cinnabar-Sea/tree/8b6326dc4c478f7d8fb0ea38c44db426832997f4). Everything used by the game build lives below this timeline’s own directory, apart from the documented toolchain and operating system libraries.

The two desktop recipes use local copies of the campaign code. Editing Ash cannot silently change the ordinary game or another timeline. No shared menu, trigger dispatcher, save migration or edition number is installed in the parent game. Run only one edition in each save directory. Git can share identical blobs across trees without sharing live files.

## Which winter belongs to Nacre?

1. The ordinary opening begins with an imperial office. Long war, occupation, displacement, low authority and a puppet government can drive it into a paper reign. A court can recover. Three winters in that state, strain of at least 90 and authority of 28 or less allow a fall.
2. The fall leaves a territorial owner at the seat and opens a vacancy. A natural collapse records a chance based on absent houses, wars and exceptionally low authority. It is capped at 46 in 100 **conditional on reaching the invitation**, not per campaign. An occupier who deliberately ends the office can instead invite certain visitation if no one intervenes.
3. Wait at least nine winters. A living claimant with completed witnesses bars the test while the claim stands. A successor can take the throne. A ferry assembly closes the invitation and suspends bids for twenty winters. At the first eligible winter, a failed roll closes this invitation. The same vacancy never rolls every winter.
4. On success the keeper borrows an existing house other than the player’s and takes the imperial seat. Defeat leaves a dated scar. An earlier visitation prevents a second one in the same campaign.

The authored openings override these starting circumstances. **The Empty Granary** sets the chance to 100 and still permits intervention. **The Last Witness** begins after the visitation, one winter into the account. **Borrowed Robes** begins with the captured seat and an open question of residence. [All fifteen houses were checked](../checks/ash/trial-import.txt).

## The other chair

[The Water Sits Down](https://github.com/KirtusJ/The-Cinnabar-Sea/tree/4ac74aeba86e2eabe2898ce7262c79aa078801cd/timelines/water) is a separate timeline. Its six offices can close at Red Stair and the chair can pass to Gonggong. Ash follows a travelling seat, rival calendars and the unclaimed years before Nacre. Each has its own build. Keep the resulting directories separate and use a fresh copy of a Whole Sea save for each.

## If the timelines meet later

Keep the historical event “the office ended” distinct from the choice of a specific successor story. For Ash, the identifying event is the unanswered vacancy after the waiting period, the claimant check and the ferry decision. A future shared selector could compare eligible stories there and record a single choice before any one of them takes the seat. This preview does not implement or set conditions for a sibling expansion.

The Ash reader keeps the original 57,344-byte SEA684.G format. Its private state occupies the half-open byte intervals 14272–14392, 14880–15000, 17904–18000 and 19840–20000 of the campaign data block. The [register](../source/ashcore.txt), [roads](../source/ashroads.txt), historical atlas and the book’s new entries belong to this build. The existing header and file names alone cannot identify a compatible sibling save. Keep the original when bringing a Whole Sea campaign forward.

The [source checks](../checks/ash/README.md) and [Windows](../checks/ash/desktop.md) and [Linux](../checks/ash/linux.md) recipes can be run after copying this directory on its own. The diagnostic captures in the catalogue illustrate different campaigns. Earlier captures can show small differences in map legend placement.
