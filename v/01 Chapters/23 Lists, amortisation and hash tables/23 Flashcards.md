---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 23
page: "flashcards"
tags: ["oc/ch23", "oc/flashcards"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 23"]]})
```

> [!tabs]
> [[23 Source Notes|Source]] [[23 Simple Notes|Simple]] [[23 Derivations|Proofs]] **Flashcards** [[23 Practice Questions|Questions]] [[23 Exam Paper|Paper]] [[23 Definitions|Defs]] [[23 Equations|Eqns]] [[22 Flashcards|◀ 22]] [[24 Flashcards|24 ▶]]

# 23 · Flashcards

> [!lede]
> 87 flashcards for chapter 23. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch23/definitions
Define: Linked list::A list in which each node stores an item and a pointer to the next node.
Define: Dynamic array::An array that copies itself into a larger block when it is full.
Define: Capacity::The number of slots available in a dynamic array, used or not.
Define: Amortised cost::The average cost per operation over the worst possible sequence of operations.
Define: Potential function::A number attached to the state of a structure that measures saved-up work in an amortised analysis.
Define: Hash function::A function that turns a key into a slot number of a table.
Define: Collision::The event that two different keys are given the same slot by the hash function.
Define: Separate chaining::Handling collisions by keeping a list of keys in each slot.
Define: Open addressing::Handling collisions by storing every key in the array itself and trying other slots in a set order.
Define: Load factor::The number of keys divided by the number of slots.
Define: Primary clustering::The growth of long runs of full slots when linear probing is used.
Define: Tombstone::A mark left in a slot when a key is deleted, so that later searches carry on past it.
Define: Rehashing::Working out a new slot for every key when the size of the table changes.
Define: Universal hashing::Choosing a hash function at random from a family in which any two keys rarely collide.

## Name the term
#flashcards/oc/ch23/terms
Which term means: A list in which each node stores an item and a pointer to the next node.::Linked list
Which term means: An array that copies itself into a larger block when it is full.::Dynamic array
Which term means: The number of slots available in a dynamic array, used or not.::Capacity
Which term means: The average cost per operation over the worst possible sequence of operations.::Amortised cost
Which term means: A number attached to the state of a structure that measures saved-up work in an amortised analysis.::Potential function
Which term means: A function that turns a key into a slot number of a table.::Hash function
Which term means: The event that two different keys are given the same slot by the hash function.::Collision
Which term means: Handling collisions by keeping a list of keys in each slot.::Separate chaining
Which term means: Handling collisions by storing every key in the array itself and trying other slots in a set order.::Open addressing
Which term means: The number of keys divided by the number of slots.::Load factor
Which term means: The growth of long runs of full slots when linear probing is used.::Primary clustering
Which term means: A mark left in a slot when a key is deleted, so that later searches carry on past it.::Tombstone
Which term means: Working out a new slot for every key when the size of the table changes.::Rehashing
Which term means: Choosing a hash function at random from a family in which any two keys rarely collide.::Universal hashing

## Equations
#flashcards/oc/ch23/equations
State the formula for: Load factor::$\alpha = \frac{n}{m}$
In $\alpha = \frac{n}{m}$, what does each symbol mean?::$\alpha$ = load factor, $n$ = number of keys, $m$ = number of slots
When do you use: Load factor?::Use when predicting the cost of a search or deciding when to resize.
State the formula for: Expected cost with chaining::$E[\text{cost}] = \Theta(1 + \alpha)$
In $E[\text{cost}] = \Theta(1 + \alpha)$, what does each symbol mean?::$\alpha$ = load factor, $1$ = the time to compute the hash and reach the slot
When do you use: Expected cost with chaining?::Use for searches in a chained table under simple uniform hashing.
State the formula for: Probes with open addressing::$E[\text{probes, unsuccessful}] \le \frac{1}{1 - \alpha}$
In $E[\text{probes, unsuccessful}] \le \frac{1}{1 - \alpha}$, what does each symbol mean?::$\alpha$ = load factor, which must be less than 1
When do you use: Probes with open addressing?::Use for uniform hashing, and as a good estimate for double hashing. Linear probing is worse.
State the formula for: Amortised cost by potential::$\hat{c}_i = c_i + \Phi_i - \Phi_{i-1}$
In $\hat{c}_i = c_i + \Phi_i - \Phi_{i-1}$, what does each symbol mean?::$\hat{c}_i$ = amortised cost of operation i, $c_i$ = its real cost, $\Phi_i$ = potential after operation i
When do you use: Amortised cost by potential?::Use for structures where cheap operations prepare for expensive ones.
State the formula for: Copies in a doubling array::$\sum_{j=0}^{k} 2^j = 2^{k+1} - 1 < 2n$
In $\sum_{j=0}^{k} 2^j = 2^{k+1} - 1 < 2n$, what does each symbol mean?::$2^k$ = the last size at which the array was full before n appends were done, $n$ = number of appends
When do you use: Copies in a doubling array?::Use when showing that n appends cost $O(n)$ in total.

## Key facts
#flashcards/oc/ch23/facts
What is the amortised cost of append on a doubling array?::$O(1)$
What is the worst-case cost of one append on a dynamic array with n items?::$\Theta(n)$, when the array must be copied.
What is the difference between amortised and average-case cost?::Amortised cost is a guarantee over any sequence. Average-case cost assumes random inputs.
What is the load factor?::The number of keys divided by the number of slots.
What is the expected cost of a search with chaining?::$\Theta(1 + \alpha)$
Why does open addressing need a load factor of at most 1?::Every key is stored in the array itself, so there cannot be more keys than slots.
What is primary clustering?::Long runs of full slots that grow under linear probing.
What is a tombstone for?::It marks a deleted slot so that searches carry on past it.
Why must keys be rehashed after a resize?::The slot depends on the number of slots, so most keys belong somewhere else.
What does universal hashing protect against?::Sets of keys that are chosen, or happen, to collide under one fixed hash function.
When is a balanced tree better than a hash table?::When you need sorted order, ranges, the smallest key, or a worst-case guarantee.

## Explain why
#flashcards/oc/ch23/why
Why does doubling give cheap appends while adding a fixed amount does not?::With doubling the copies form a geometric series, which adds up to less than 2n. With a fixed increase they form an arithmetic series, which adds up to about n squared.
Why is a dynamic array halved only when it is a quarter full?::If it were halved at half full, adding and removing one item at the boundary could copy the whole array each time. Waiting leaves room for many operations between copies.
Why can a key not simply be removed from an open addressing table?::Other keys may have been placed later in the same probe sequence. An empty slot would make a search for them stop too early.
Why does linear probing do well in practice despite clustering?::The slots it checks are next to each other in memory, so they are often already in the cache. At a moderate load factor the runs are short.
Why does a server use a random seed in its hash function?::An attacker who knows the function can send many keys that land in the same slot, which makes every operation slow. A secret random choice makes such keys hard to find.

## True or false
#flashcards/oc/ch23/truefalse
True or false: Every hash table search takes constant time in the worst case.::False. The worst case is linear, when all keys fall in one slot. Constant time is the expected cost.
True or false: The load factor of a chained table can be greater than 1.::True. Each slot can hold more than one key.
True or false: Amortised analysis relies on random inputs.::False. It is a worst-case bound on the total cost of a sequence.
True or false: Growing an array by a factor of 1.5 also gives constant amortised appends.::True. Any constant factor above 1 gives a geometric series.
True or false: Two equal keys must always have the same hash value.::True. Otherwise a search could look in the wrong slot.
True or false: A perfect choice of fixed hash function prevents collisions for every set of keys.::False. With more possible keys than slots, some set of keys always collides.
True or false: Scanning an array and a linked list of the same length take the same time in practice.::False. Both are linear, but the array is usually much faster because of caching.

## Quick questions
#flashcards/oc/ch23/mcq
A dynamic array doubles when full. What is the total cost of n appends to an empty array?::$\Theta(n)$ (There are n writes and fewer than 2n copies.)
A chained hash table has 200 slots and 300 keys. What is the expected number of keys looked at in an unsuccessful search under simple uniform hashing?::1.5 (It is the load factor, 300/200.)
A table uses open addressing with uniform hashing at load factor 0.8. What is the bound on the expected probes in an unsuccessful search?::5 ($1/(1 - 0.8) = 5$.)
What does "amortised O(1)" guarantee?::Any sequence of n operations costs O(n) in total (A single operation may still be slow.)
Which operation is faster on a doubly linked list than on an array?::Removing a node that you already hold a pointer to (Only the neighbouring pointers have to change.)
Keys 12, 22, 32 are inserted into an empty table with 10 slots using h(k) = k mod 10 and linear probing. Where is 32?::Slot 4 (Slots 2 and 3 are already taken by 12 and 22.)
Which is a sound reason to choose a balanced tree rather than a hash table?::The program often asks for all keys between two values (A hash table keeps no useful order.)
Which hash function on strings is worst for a table that stores many anagrams?::The sum of the character codes (Anagrams have the same characters, so they have the same sum.)

## Cause and effect
#flashcards/oc/ch23/cause
What does this lead to: A dynamic array is full when an item is appended?::Every item is copied to a larger block
What does this lead to: An array grows by a fixed number of slots each time?::The total cost of n appends is quadratic
What does this lead to: The load factor rises towards 1 with open addressing?::Probe sequences become very long
What does this lead to: A deleted slot is marked as empty?::Searches for later keys in the probe sequence can fail
What does this lead to: Many keys have the same hash value?::Searches slow down towards linear time
What does this lead to: The number of slots changes?::Every key must be rehashed

## Common mistakes
#flashcards/oc/ch23/mistakes
What is wrong with: "Append is $O(n)$ because the array is sometimes copied, so n appends cost $\Theta(n^2)$."::Copies are rare. The total for n appends is $\Theta(n)$ with doubling.
What is wrong with: "Inserting into the middle of a linked list is always $\Theta(1)$."::It is constant only if you already have a pointer to the place. Finding the place takes linear time.
What is wrong with: "A good hash function never causes collisions."::Collisions must exist when there are more possible keys than slots. A good function makes them rare.
What is wrong with: "After a resize, keys can stay in the same slot numbers."::The slot depends on m, so every key must be rehashed.
What is wrong with: "The potential in an amortised analysis is memory or time that the computer really stores."::It is only a device in the proof and does not appear in the program.

## Sequences
#flashcards/oc/ch23/order
Put in order: Appending to a full dynamic array::Notice that the size equals the capacity → Allocate a new block with twice the capacity → Copy every item into the new block → Release the old block → Write the new item and increase the size
Put in order: Inserting a key with chaining::Compute the hash of the key → Reduce it to a slot number → Search the chain in that slot for the key → If it is there, replace its value, otherwise add it to the chain → If the load factor is now too high, resize and rehash every key

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
