# Lattice working board

This project runs the Lattice backend directly on Canary 0.1.2. The board is carried as flat text so the only executable languages in the project are Emperor family languages. Each baseline pins old and current revision numbers using the checked **lattice_pins** kernel. A zero means current. One marks a changed reference. Two marks an essential change. The checked **canary_reach** kernel from Lattice follows the links to determine which other parts need review. A distance of 4294967295 means outside that change. Revision changes and clearance of their consequences are distinct. Read the notes beside the arrays.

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
