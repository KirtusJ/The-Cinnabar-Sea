# The quartermaster's checks

A 49-strong company with 55% guards, 20% scouts and 25% pioneers fields 27, 10 and 12 soldiers. The game rounds **two boundaries** and assigns the middle file the remainder. Rounding three files independently would sometimes create or lose troops.

[Lean](Cinnabar.lean) checks the arithmetic and transitions below. [Witness](Witness.txt) runs the corresponding Humboldt functions and emits **528 Lean equalities** for the kernel to check against the model. [Audit](Audit.txt) also runs independent enumerations, save round trips and the first 50 winters of 120 campaigns. The [captured totals](replay.log) come from this last program.

## What is covered

| Rule | Checked result |
|---|---|
| [Companies](../source/companies.txt) | The files sum to the headcount. With valid shares and seven or more troops every file receives someone. Each affordable reallocation to an uncapped branch moves five or ten points, keeps the 15–60 bounds and preserves the total. |
| [Field signals](../source/companies.txt) | The attack flag and both postures survive packing. Hold checks Flank, Flank checks Breach, Breach checks Hold. The counter contributes four points before scaling. Holding the battle result and other conditions fixed, losses cannot decrease on moving from Hold to Flank to Breach. Different signals can also change who wins. |
| [War council](../source/counsel.txt) and [resolution](../source/marches.txt) | The preview counts every winning pair among the 31 × 31 possible throws, including signed strength gaps. Equal strengths give the attacker 465 winning pairs and the defender 496. One extra attack point converts exactly the old ties. The displayed percentages add to 100.0. |
| [First-age petitions](../source/halls.txt) | Two prior choices distinguish four different closing cards. The third ruling sets the license or monopoly and closes the chain. Timely rulings without interruptions put the last scheduled hearing by season 18. Competing mail, exile and early hearings under pressure affect actual dates. |

The dice proof concerns the possible roll pairs at the displayed strengths. It makes no independence claim for the seeded rolls. The Lean model covers the named rules, with finite integration checks at the Humboldt boundary. The compiler, save codec, scheduling under every political state and overall balance remain outside those proofs.

## Splendida

The small integer certificates check arithmetic assumptions in the same source. [Donor](Donor.spo1) establishes that the larger of the two unchosen branches can spare at least five percentage points. [Report](Report.spo1) bounds the last byte of the fourth remembered battle within the army register. [Third](Third.spo1) bounds an accepted successor within the 105 authored cards.

[Overrun](Overrun.spo1) deliberately permits a successor from stage 3, the first closing card. Court 14 choosing option 0 would read row 105, one beyond the final row 104. The checker must report `REFUTED` and exit with code **2**. The shipping rules end the chain at that card.

## Reproduction

Use the repository root and a scratch build directory. The check used Lean 4.19.0 with `Std`, [Humboldt 0.6.0](../BUILD.md) and the [Splendida](https://github.com/KirtusJ/Splendida) order checker. The local Splendida checker used here had SHA-256 `c0de900c6fd9adef3aef820a224e5f3b01901c1de88cc905482e12924536ccc5`. Supply the three commands on the path. Preserve LF line endings in order claims and certificates because the evidence binds the exact statement bytes.

```sh
lean proof/Cinnabar.lean
splendida-order check proof/Donor.spo1 proof/Donor.spe1
splendida-order check proof/Report.spo1 proof/Report.spe1
splendida-order check proof/Third.spo1 proof/Third.spe1
```

Run the negative control separately.

```sh
splendida-order check proof/Overrun.spo1 proof/Overrun.spx1
```

The following shell commands stage files and call the compilers. The programs read the same catalogs and link the same game rules as the desktop build. The compiler needs `--allow functions` because the linked interface references rendering functions. This check runs without opening a window.

```sh
mkdir -p build/proof/rules
cp source/*.txt proof/Audit.txt proof/Witness.txt build/proof/rules/
humboldt run source/library.txt catalog/basin.txt catalog/spine.txt catalog/tide.txt catalog/accounts.txt --read catalog --output build/proof/book
humboldt run source/weave.txt =Audit --read build/proof/rules --output build/proof/audit.txt
humboldt run build/proof/audit.txt build/proof/book --allow functions --steps 15000000000 --memory 1000000000
humboldt run source/weave.txt =Witness --read build/proof/rules --output build/proof/witness.txt
humboldt run build/proof/witness.txt build/proof/book proof/Cinnabar.lean --allow functions --steps 15000000000 --memory 1000000000 --output build/proof/Witnessed.lean
lean build/proof/Witnessed.lean
```

Witness appends closed propositions for 63 combat margins, 45 opening file counts and two fields for each of 210 choices. Only integer observations become Lean terms. Lean decides the equalities against the definitions.

The isolated story replay takes every choice path and saves after each ruling. The second replay uses normal annual scheduling at seed 684. Each of the fifteen courts takes all eight ruling sequences, chooses the first response to other letters and issues no state orders. Other courts act normally. That run reached all 120 settlements by season 17. Traveler counts and dates can change with AI tuning.

## Army records in Banners at Supper

Run `lean proof/Commands.lean` with Lean 4.19. [These four lemmas](Commands.lean) cover the arithmetic used by `army` and `keepRoll`. The 30 auxiliary records occupy disjoint 80-byte intervals below the local defense area. The ordered pair of formation numbers fits in four bits and decodes uniquely, including the fallback defender. This proof models the index formulas. [Save and battle tests](../checks/FrontTrials.md) check how the running game uses them.

## Courts of Smoke

Run `lean proof/Registers.lean` and `lean proof/Peace.lean` from the project root. In Lean 4.19 the first file checks fourteen statements, the second eleven. The printed dependencies distinguish computation from proofs using the standard axioms. No user axioms are needed.

[Registers](Registers.lean) covers the packet imports, their disjoint remapped identifiers, the school, intelligence and ferry addresses, the four 58-byte contact maps and timer arithmetic. It also checks the equivalence of a positive remaining pact duration and a contact date strictly before the printed expiry winter. [Peace](Peace.lean) checks pair symmetry and storage, the payer's bound, exchange, tower terms, quiet offers and the signature boundary.

[The Splendida claim](Sight.spo1) bounds the last sight record for fifteen courts at closes 0–200. [Its certificate](Sight.spe1) accompanies a [negative control](Phantom.spo1) with an extra close. [The counterexample](Phantom.spx1) uses court 14 at close 201.

These statements address the index and arithmetic models only. [The runtime trials](../checks/SmokeReview.md) cover the actual order, display, disk and combat paths.
