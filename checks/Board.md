# Lattice working board

This project runs the Lattice backend directly on Canary 0.1.2. The original board uses flat text so its checks can run within the Emperor family of languages. The game uses the same toolchain. The Ninth Mouth also includes optional art, analysis and browser tools. Each baseline pins old and current revision numbers using the checked **lattice_pins** kernel. A zero means current. One marks a changed reference. Two marks an essential change. The checked **canary_reach** kernel from Lattice follows the links to determine which other parts need review. A distance of 4294967295 means outside that change. Revision changes and clearance of their consequences are distinct. Read the notes beside the arrays.

| Index | Record | Feeds |
|---|---|---|
|0|References and scope|1 2 3 4|
|1|Realm design|5 6 7 8|
|2|Geology|3 5 6|
|3|Blender art|4 9|
|4|Heliograph|9 10|
|5|Province topology|6 9|
|6|Simulation|7 8 9 11|
|7|Events and memory|9 11|
|8|Realm ideas and missions|9 11|
|9|Presentation and input|10 12|
|10|Linux executable|12|
|11|Campaign trials|13|
|12|Interface trials|13|
|13|Delivery| |

Upstream Lattice modules carry SHA-256 2d6b901067e206941ccc0b0fd6b7e9f258c32f589d3151c66091f81e91fdb034 (lattice) and bb0c8106444e00c0689f2af97d70647a90f9a41132de26d075cc61a17a30fff7 (graph). [Lattice](https://github.com/KirtusJ/Lattice) provides the original backend, independently of its desktop interface. The reach input uses row offsets, N, destination indices, M, seed distances and an empty queue. The pin input uses triples of previous revision, current revision and role, N and output space.

## Roads and Regiments

Baselines 15 through 21 track the new projection, suppliers, standing armies, hearing paths and the recorded outcome of contact. Follow the latest replay, simulation and delivery pins back to those inputs. The numbers above describe dependencies between projects. A second graph tests the content itself.

[Linkage](../source/linkage.txt) reads the packed book, checks the court, stage and choice codes, then emits a 371-vertex graph for the Lattice reach kernel. [All sources](Reach-15.txt) reach 366 vertices. Each of the [Yun](Reach-0.txt), [Orun](Reach-5.txt) and [Suy](Reach-12.txt) runs reaches 31. The independent trials in [PetitionTrials](PetitionTrials.md) traverse the actual schedule, save and answer paths.

| Vertices | Meaning |
|---|---|
| 0–239 | Sixteen per court. Offset 0 starts the household, 1–7 select authored cards, 8–15 name the eight rulings at the leaves. |
| 240–254 | Opening customer seats. Five seats have no inbound charter at the start. They can be reached as successor buyers after a conquest. |
| 255–269 | Standing companies. Each receives consequences from the local decisions and supplies. |
| 270–274 | Unlanded companies, linked to the host chosen by the opening winter. |
| 275–280 | Two field stories, each with a first letter and two possible replies. |
| 281–325 | Three possible commands per court, linked to the field letters. |
| 326–370 | Three first bowls per court. Local household, troops or visiting buyer. |

An edge records a possible dependency. The graph assigns no probability to that event. The [512 histories](campaigns-512.txt), [input tests](MapTrials.md), [frame log](frames-1080.txt) and [arithmetic checks](../proof/README.md) address different claims.

## Banners at Supper

[Patrons](24-Sponsors.txt), [captains](25-Captains.txt) and [presentation](26-Ribbons.txt) track the changes to the rules and to the controls that call them. The [release pin](27-Release.txt) ties the delivered build to the [observed campaigns](FrontTrials.md), [court tests](CourtUI.md), [guest choices](Banquet.md) and [release review](SupperReview.md). The full walk seeds both the households and the first bowls. The missing opening buyers are nodes 240, 245, 247, 251 and 253. A reachable command still needs its patron, troops and a legal order in an actual game.

## Courts of Smoke

* [28. Grounding](28-Ground.txt) records which failures the supplied campaign accounts could actually establish. The [old census](smoke-before-40.txt) and [first integrated rules](smoke-assembly-40.txt) differ enough to require a fresh cohort.
* [29. Statutes](29-Statutes.txt) caught an overcorrection in the defense of Red Stair. [30. The bell](30-Bell.txt) and [31. Heat](31-Heat.txt) followed both sets of rulings into their old boundary years. See [the four graph controls](../design/Tides.md#testing-the-alternatives) and [the school returns](StoryPaths.md).
* [32. Markets](32-Market.txt) traced charter access, civilian passes and public spending. [33. Reports](33-Reports.txt) followed the Iro findings across politics, battle order, the atlas, color and treaty thresholds. [34. Deeds](34-Deeds.txt) links the 201 observations and the replay pages to tests of interaction and storage.
* [35. Linux](35-Linux.txt) closes the integration review. See [the campaign evidence](SmokeReview.md) for what has been measured. A clean graph edge makes no claim about the player's experience.

## The Empire Below

The [night post report](below/lattice/Empire-Below.html) follows the routes, unlanded courts and imperial hearings. [Review data](below/lattice/Empire-Below.lattice.json) · [Packet checks](below/lattice/Checks.json) · [Campaign trials](Below.md)

The [Common Table report](people/lattice/Common-Table.html) follows household choices, exile, optional play, memory and deployment. It includes the inventory and wake reward tests. [Review data](people/lattice/Common-Table.lattice.json) · [Packet checks](people/lattice/Checks.json) · [Campaign trials](CommonTable.md)

## The Ninth Mouth

The [world boss review](ninth/lattice/Ninth-Mouth.html) follows five questions from the opening design to the portable build. The [Lattice workspace](ninth/lattice/Ninth-Mouth.lattice.json) records 17 claims and supporting records with 20 links. The [integrity check](ninth/lattice/Checks.json) covers the graph and the [verdict packet](ninth/lattice/Ninth-Mouth.packet.json). The [actual trials](NinthTrials.md) cover warnings, succession, chapter play, rendering and clean builds. The board records the original hackathon handoff before integration on main.
