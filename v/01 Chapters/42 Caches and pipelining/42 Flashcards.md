---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 42
page: "flashcards"
tags: ["oc/ch42", "oc/flashcards"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 42"]]})
```

> [!tabs]
> [[42 Source Notes|Source]] [[42 Simple Notes|Simple]] [[42 Derivations|Proofs]] **Flashcards** [[42 Practice Questions|Questions]] [[42 Exam Paper|Paper]] [[42 Definitions|Defs]] [[42 Equations|Eqns]] [[41 Flashcards|◀ 41]] [[43 Flashcards|43 ▶]]

# 42 · Flashcards

> [!lede]
> 88 flashcards for chapter 42. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch42/definitions
Define: Temporal locality::The tendency to use the same data again soon.
Define: Spatial locality::The tendency to use data near a recent access soon.
Define: Cache block::The fixed-size unit, often 64 bytes, moved between levels of the hierarchy.
Define: Tag::The high address bits stored with a cache line to show which block it holds.
Define: Associativity::The number of lines in each set, which is the number of places a given block may go.
Define: Conflict miss::A miss caused by too many blocks mapping to one set although there is room elsewhere.
Define: AMAT::Average memory access time: the hit time plus the miss rate times the miss penalty.
Define: Write-back::A policy that writes a changed block to the next level only when it is evicted.
Define: Write-through::A policy that sends every write to the next level at once.
Define: Dirty bit::A flag showing that a cached block has been changed and not yet written back.
Define: Data hazard::A pipeline problem in which an instruction needs a result that is not ready.
Define: Forwarding::Passing a result directly from a later pipeline stage to an earlier one before it is written to a register.
Define: Load-use hazard::A data hazard in which an instruction uses the value loaded by the one just before it.
Define: Branch prediction::Guessing the outcome of a branch so that fetching can continue.
Define: CPI::The average number of clock cycles per instruction.

## Name the term
#flashcards/oc/ch42/terms
Which term means: The tendency to use the same data again soon.::Temporal locality
Which term means: The tendency to use data near a recent access soon.::Spatial locality
Which term means: The fixed-size unit, often 64 bytes, moved between levels of the hierarchy.::Cache block
Which term means: The high address bits stored with a cache line to show which block it holds.::Tag
Which term means: The number of lines in each set, which is the number of places a given block may go.::Associativity
Which term means: A miss caused by too many blocks mapping to one set although there is room elsewhere.::Conflict miss
Which term means: Average memory access time: the hit time plus the miss rate times the miss penalty.::AMAT
Which term means: A policy that writes a changed block to the next level only when it is evicted.::Write-back
Which term means: A policy that sends every write to the next level at once.::Write-through
Which term means: A flag showing that a cached block has been changed and not yet written back.::Dirty bit
Which term means: A pipeline problem in which an instruction needs a result that is not ready.::Data hazard
Which term means: Passing a result directly from a later pipeline stage to an earlier one before it is written to a register.::Forwarding
Which term means: A data hazard in which an instruction uses the value loaded by the one just before it.::Load-use hazard
Which term means: Guessing the outcome of a branch so that fetching can continue.::Branch prediction
Which term means: The average number of clock cycles per instruction.::CPI

## Equations
#flashcards/oc/ch42/equations
State the formula for: Average memory access time::$AMAT = t_{hit} + m \times t_{penalty}$
In $AMAT = t_{hit} + m \times t_{penalty}$, what does each symbol mean?::$t_{hit}$ = hit time, $m$ = miss rate, $t_{penalty}$ = extra time for a miss
When do you use: Average memory access time?::Use for one level. For several levels, put the AMAT of the next level in as the penalty.
State the formula for: Address fields::$b = \log_2 B, \qquad s = \log_2 \frac{C}{B E}, \qquad t = a - s - b$
In $b = \log_2 B, \qquad s = \log_2 \frac{C}{B E}, \qquad t = a - s - b$, what does each symbol mean?::$B$ = block size in bytes, $C$ = cache size in bytes, $E$ = ways per set, $a$ = address bits, $b$ = offset bits, $s$ = index bits, $t$ = tag bits
When do you use: Address fields?::Use for splitting an address into its tag, index and offset.
State the formula for: Pipeline cycles::$N = k + (n - 1) + \text{stalls}$
In $N = k + (n - 1) + \text{stalls}$, what does each symbol mean?::$N$ = total cycles, $k$ = number of stages, $n$ = number of instructions
When do you use: Pipeline cycles?::Use for a single-issue pipeline.
State the formula for: CPI with branch prediction::$CPI = 1 + f \times m \times p$
In $CPI = 1 + f \times m \times p$, what does each symbol mean?::$f$ = fraction of instructions that are branches, $m$ = misprediction rate, $p$ = penalty in cycles
When do you use: CPI with branch prediction?::Use when wrong predictions are the only source of stalls.
State the formula for: Processor time::$T = I \times CPI \times t_{cycle}$
In $T = I \times CPI \times t_{cycle}$, what does each symbol mean?::$T$ = running time, $I$ = number of instructions, $t_{cycle}$ = clock cycle time
When do you use: Processor time?::Use for comparing processors. Clock speed alone is not enough.

## Key facts
#flashcards/oc/ch42/facts
Which address bits form the block offset?::The lowest $\log_2 B$ bits.
How many sets are in a cache of size C with block size B and E ways?::$C / (B \times E)$.
What are the three kinds of cache miss?::Compulsory, capacity and conflict.
What is a fully associative cache?::One with a single set, so that a block can go in any line.
When does a write-back cache update the next level?::When a dirty block is evicted.
How many cycles do n instructions take on a k-stage pipeline with no stalls?::$k + n - 1$.
What sets the clock period of a pipeline?::The slowest stage plus the register overhead.
How many stalls does a load-use hazard cost with forwarding in the five-stage pipeline?::One.
How many times is a 2-bit predictor wrong per run of a long loop, once warmed up?::Once, at the exit.
What remains after wrongly predicted instructions are discarded?::Changes to the cache, which Spectre-type attacks measure.

## Explain why
#flashcards/oc/ch42/why
Why are data moved in blocks and not single bytes?::Programs have spatial locality, so nearby bytes are likely to be needed soon, and one long transfer is cheaper than many short ones.
Why does each cache line store a tag?::Many memory blocks map to the same set, so the tag is needed to tell which one is present.
Why can a load-use hazard not be removed by forwarding alone?::The loaded value exists only at the end of the memory stage, but the next instruction needs it at the start of its execute stage, one cycle earlier.
Why does a write-back cache use less bandwidth than a write-through cache?::Several writes to the same block are combined into one transfer when the block is evicted.
Why does a 2-bit predictor beat a 1-bit predictor on loops?::One unusual outcome at the loop exit does not change its strong prediction, so it is still right when the loop is next entered.

## True or false
#flashcards/oc/ch42/truefalse
True or false: A larger block size always lowers the miss rate.::False. Beyond a point there are too few blocks, and useful data is evicted.
True or false: Pipelining shortens the time for one instruction.::False. It raises throughput. A single instruction takes slightly longer because of the register overhead.
True or false: In a direct-mapped cache there is no choice of which line to evict.::True. Each block has exactly one place to go.
True or false: A cache with a 99% hit rate has a third as many misses as one with 97%.::True. The miss rates are 1% and 3%.
True or false: The tag is the lowest part of the address.::False. The tag is the highest part. The offset is the lowest.
True or false: Fully associative caches have no conflict misses.::True. Any block can go in any line, so misses are compulsory or capacity misses.
True or false: With forwarding, no data hazard ever causes a stall.::False. An instruction that uses a value loaded by the one before it still waits one cycle.

## Quick questions
#flashcards/oc/ch42/mcq
A 16 KiB direct-mapped cache has 64-byte blocks. How many index bits are there?::8 (16384 / 64 = 256 sets, and 256 is 2 to the power 8.)
The hit time is 2 cycles, the miss rate is 10% and the miss penalty is 50 cycles. What is the AMAT?::7 cycles (2 + 0.1 × 50 = 7.)
Two arrays used together keep evicting each other, although most of the cache is empty. What would help most?::Higher associativity (These are conflict misses.)
What does the dirty bit show?::The block differs from the copy in the next level (A dirty block must be written back when evicted.)
How many cycles do 100 instructions take on a 5-stage pipeline with 12 stall cycles?::116 (5 + 99 + 12 = 116.)
`load r1, 0(r2)` is followed directly by `add r3, r1, r4` on the five-stage pipeline with forwarding. How many stalls are needed?::1 (The loaded value is ready only after the memory stage.)
Pipeline stages take 100, 120, 150, 110 and 90 ps, and registers add 10 ps. What is the shortest clock period?::160 ps (The slowest stage plus the register overhead.)
A 1-bit predictor meets a loop branch taken 9 times and then not taken, and the loop is run many times. How many wrong guesses per run?::2 (It is wrong at the exit and wrong again at the first branch of the next run.)

## Cause and effect
#flashcards/oc/ch42/cause
What does this lead to: A matrix stored by rows is read down its columns?::Almost every access touches a different block, so the miss rate is high.
What does this lead to: Associativity is increased?::Conflict misses fall, but each lookup compares more tags.
What does this lead to: One pipeline stage is much slower than the others?::The clock must slow down to fit it, and the speedup falls.
What does this lead to: A branch is predicted wrongly?::The instructions fetched after it are discarded and cycles are lost.
What does this lead to: A dirty block is evicted?::It must be written to the next level before its line is reused.
What does this lead to: The compiler moves an unrelated instruction between a load and its use?::The load-use stall disappears.

## Common mistakes
#flashcards/oc/ch42/mistakes
What is wrong with: "A five-stage pipeline always gives a speedup of five."::Unequal stages, register overhead and hazards all reduce it.
What is wrong with: "The index bits are the lowest bits of the address."::The lowest bits are the offset. The index comes next, then the tag.
What is wrong with: "The number of sets is the cache size divided by the block size."::You must also divide by the number of ways. That formula is right only for a direct-mapped cache.
What is wrong with: "A higher clock rate always means a faster processor."::Running time also depends on the number of instructions and the CPI.
What is wrong with: "A miss costs only the miss penalty."::The hit time is paid as well, because the cache is checked first.

## Sequences
#flashcards/oc/ch42/order
Put in order: Reading an address from a set-associative cache::Split the address into tag, index and offset → Use the index to select a set → Compare the tag with the tag of every valid line in the set → On a miss, choose a line to evict and write it back if dirty → Load the block and store its tag → Use the offset to pick the bytes wanted
Put in order: Stages of the classic pipeline::Fetch the instruction → Decode and read registers → Execute or work out the address → Access data memory → Write the result to a register

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
