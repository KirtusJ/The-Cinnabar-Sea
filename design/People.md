# The things they carry

A soldier changes clothes when the age turns. A family keeps a tool until its handle wears through. The twenty civilian pieces use the same wool, profile and recessed ear cups as the guards. At a distance the work in the paws tells you who has the floor. At the writing desk look at which way the head turns.

| Cast | Resident | Gesture and detail |
| --- | --- | --- |
| R00 | Jiawen of Yun | A horn curves down from the ear. The lock is the only room at court where a whisper travels farther than a shout. |
| R01 | Mian of Tao | Every tenth reed in the sleeping roll is dark. A road can be surveyed in beds. |
| R02 | Renshu of Lin | Two hollow clay paws, warm from the stove, have the right shape for the toes of wet boots. |
| R03 | Sui of Sen | The square of indigo is a seed test, ten pockets by ten. Check the white roots coming through. |
| R04 | Rongsi of Hei | Yellow ties cling to the teeth of the rake that brings up the training coats. |
| R05 | Ulu of Orun | A wooden bird rides the water. Follow its bill to read the order at the spring. |
| R06 | Seki of Kha | He has opened the little jaw so that even a courtier at the back can count the missing teeth. |
| R07 | Nim of Miro | Two pieces of a clay fish travel by different boats. The fracture is a warehouse key. |
| R08 | Oto of Dais | Salt goes east as feathers. The bidders get to see the heron whole only once. |
| R09 | Amei of Pel | A bamboo probe for sniffing orchard rot makes a fine flute between inspections. |
| R10 | Tavi of Nar | Lifting the refuge door off its hinges takes a moment. Bringing it back with a traveler aboard takes all night. |
| R11 | Semu of Vel | A grinning little foreman earns a living hanging from the short end of a crane. |
| R12 | Peni of Suy | The two chambers of a listening gourd carry the sound of gravel moving under a silk bank. |
| R13 | Omai of Iro | The whale is hollow. The name on the peg that falls through its mouth makes someone answer for a voyage. |
| R14 | Lunu of Ami | A quilted boot takes the knock out of a paddle blade. The nursery sleeps inches above the boat. |
| R15 | Pona, ferry apothecary | A small kettle rides on a broad wicker tray. The last sprig of medicine travels tucked into a hat. |
| R16 | Tuk, bell captain | A bronze mask catches the light when the bell goes up. A warning can travel without a name. |
| R17 | Eni, courier | Two baskets keep outgoing letters apart from the replies. A bird finds room on the shoulder. |
| R18 | Suon, salt runner | Suon lifts a pannier at either end of a cane yoke. With the blue cloth off there is no mistaking the cargo. |
| R19 | Lei, roving examiner | Round spectacles, a winged office cap and a register whose lower roll has slipped the clerk's grasp. |

## Turning the pieces

The figures are office portraits. They preserve the first holders and the tools that made those offices possible. On the reverse, Renshu brings a pair of wet boots back to the stove. Nim keeps the broken tails tucked under her hat. Seki carries a pit hammer where he can pull it free with either paw. Pona's medicine chest has twelve drawers. The little brass handles catch the light as she turns.

## Workshop

The four rows follow [basin](../catalog/basin-seats.txt), [spine](../catalog/spine-seats.txt), [tide](../catalog/tide-seats.txt) and [strangers](../catalog/strangers-seats.txt). Each register number matches the two digits after R. The Heliograph model index adds 86. The gallery spaces the feet by 3,000 units horizontally and 2,900 vertically. Figure R02 stands at the origin. The [material register](../art/panda-notes.md) applies to all twenty. Each figure has its own posture, proportions, working gear and costume.

From the art directory use Humboldt to recreate and check the exchange geometry. Keep residents.mtl beside the result when importing to Blender.

    humboldt run people.txt compass.bin --output residents.obj --steps 8000000000 --memory 500000000
    humboldt run people.txt compass.bin =report
    humboldt run peopleaudit.txt residents.obj =contacts --steps 8000000000 --memory 500000000

The pre-import gallery has 65,410 vertices and 2,942 closed shells. Triangulation yields 119,052 faces. The largest figure by triangle count is Sui with 8,348. Every boot plane starts at zero. The independent audit found no flat triangles, open edges, disconnected groups or nonpositive volumes. These are intersecting, separately finished parts. Contact tests detect detached pieces and allow deliberate overlaps such as paws gripping a handle. The test reads the workshop OBJ before Blender reorders faces or writes additional vertex attributes.

Exchange OBJ SHA-256 `dc4308517da3358d58b7a82cc0a3eeb2feaf488a438b80270927d0f03293c0b3`.
