# The Mountains Are Counting

An expansion for The Cinnabar Sea: six mountains, five dragons, and the one on Buzhou.

Press **D** on the map. You may climb one mountain a year. It never takes a seal.

In the chapters of The Ninth Mouth and The Empire Below the mountains sleep until you take over the court. In *A Foot of Matting*, which starts with three winters left, they never wake.

![Jiao, awake at Rainstairs in 716](plates/MountainsJiao.png)

## The mountains

| Mountain | District | Who | Wakes | What it wants from a court |
|---|---|---|---|---|
| Red Gill | Rainstairs | Jiao, the river dragon | 716 | That you have never asked any mountain for rain |
| The Banked Hearth | Cinder Ford | Zang, who keeps the silver | 734 | 200 silver in the house; 60 stays with him |
| Dry Heaven | Mare's Rest | Ying, the winged one | 778 | Four districts or fewer, and not the throne |
| Nine Turn | Bell Crag | Pan, who has not moved | 802 | Peace of 85 and no war |
| The Green Tooth | High Tooth | Qiu, who always says yes | 826 | Nothing. She has never refused anybody |
| **Buzhou** | Goat Track | Nobody goes up there | 870 | |

## What you can do up there

- **Ask for rain.** You get 24 rice and 4 peace. It costs nothing.
- **Stay and listen.** 10 silver and 8 rice. Each mountain has three things to say, six years apart. Trust +15 each time. In exile you pay what you have.
- **Make a compact.** At 30 trust, if you are what that dragon wants. A gift every year, 15 legacy, and its help at the end. It is read again every winter and ends when you stop being what it trusted.

Other courts go up too. They ask for rain in a bad year, and now and then one of them gets to a dragon before you.

## When one wakes

A dragon that is sworn, or that has told you everything, turns over and goes on sleeping. Any other is awake for five winters. Each winter it shows a sign.

| Order | Price | Does | Counters |
|---|---|---|---|
| Ward the village | 10 rice | Nobody is hurt this winter | It is tearing at the village |
| Take the pearl | 12 silver | If it meets the sign, no strike next winter | It holds its pearl in its teeth |
| Touch the scale | 12 silver, 4 rice | The hardest blow. Miss the sign and it comes for you next | It rears up with its throat bare |

The other courts send crews if they can pay for them. Killing a dragon pays well. It is heard on the other mountains.

## Buzhou, 870 to 883

![Buzhou above the basin in 874](plates/MountainsMap.png)

There are three ways to end it, and one way not to. What you heard on the other five decides how many of them are open to you. I will not say more here. [The design notes](../design/Dragons.md) tell everything, including the ending; read them afterwards.

## What is old and what is ours

From the old books:

- **The one on Buzhou** is Zhulong, also called Zhuyin, from the *Shanhaijing*: a person's face, a red snake's body, day when the eyes open and night when they shut, winter and summer in one breath, no food, no sleep. [Zhulong](https://en.wikipedia.org/wiki/Zhulong_(mythology))
- **Buzhou** is the pillar of heaven that the water god Gonggong broke with his head. The sky has leaned to the north-west ever since, and the rivers run to the south-east. [Mount Buzhou](https://en.wikipedia.org/wiki/Mount_Buzhou)
- **Ying** is Yinglong, the winged dragon who fought for the Yellow Emperor, could not go home to heaven, and brought drought wherever she stayed. [Yinglong](https://en.wikipedia.org/wiki/Yinglong)
- **Touch the scale** is from *Han Feizi*, chapter 12: a dragon can be tamed and ridden, but under its throat are scales that lie the wrong way, and it kills whoever touches them. [Notes on Han Feizi](https://sites.nd.edu/peter-moody/?p=33)
- **Five colours, five quarters** follow the rain rite in which coloured dragons were made to call rain. [Coercing the Rain Deities in Ancient China](https://www.journals.uchicago.edu/doi/10.1086/462793)
- **A river that is paid in people** is the story of Ximen Bao, who stopped the yearly bride by sending the priests down to ask the river god in person. [Ximen Bao](https://en.wikipedia.org/wiki/Ximen_Bao)

Jiao, Pan, Qiu and Zang take their names from the traditional kinds *jiaolong*, *panlong*, *qiulong* and *fuzanglong*. We used the common descriptions of them and did not check an early text for each.

Ours: that they are a family, what the counting is, what rain costs, and everything that is said on the mountains.

## For builders

`source/dragons.txt` holds the rules, `source/dragondesk.txt` the screens, `catalog/dragons.txt` the words. The plates were made in Blender with the scripts in `art/dragons`. The state lives in 480 bytes of the expansion register that were empty, so saves keep their size and older saves open. Trials: [checks/DragonTrials.md](../checks/DragonTrials.md).
