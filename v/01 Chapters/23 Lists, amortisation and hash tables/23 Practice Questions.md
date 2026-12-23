---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 23
page: "questions"
tags: ["oc/ch23", "oc/questions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 23"]]})
```

> [!tabs]
> [[23 Source Notes|Source]] [[23 Simple Notes|Simple]] [[23 Derivations|Proofs]] [[23 Flashcards|Flashcards]] **Questions** [[23 Exam Paper|Paper]] [[23 Definitions|Defs]] [[23 Equations|Eqns]] [[22 Practice Questions|◀ 22]] [[24 Practice Questions|24 ▶]]

# 23 · Practice Questions

> [!lede]
> 30 questions for chapter 23

> [!about]- How this page works
> 16 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 23})
```

> [!list]- Show all 30 questions as one long list (for searching or printing)
> ### Question 23-1
> Describe how a key is searched for in a table that uses linear probing. [4]
>
> > [!mine]- Mark scheme
> > - compute the hash of the key to get the first slot ✓
> > - if the slot holds the key, it is found ✓
> > - if the slot holds another key or a tombstone, move to the next slot, wrapping round at the end ✓
> > - stop with "not found" at an empty slot, or after every slot has been tried ✓
>
>
> ### Question 23-2
> Compare separate chaining with open addressing. [4]
>
> > [!mine]- Mark scheme
> > - chaining stores colliding keys in a list outside the array ✓
> > - open addressing stores every key in the array itself and probes other slots ✓
> > - chaining still works with a load factor above 1 ✓
> > - open addressing uses the cache better but slows sharply as the load factor nears 1 ✓
>
>
> ### Question 23-3
> Explain the accounting method for appends to a doubling array. [3]
>
> > [!mine]- Mark scheme
> > - each append is charged a fixed amount such as 3 ✓
> > - one unit pays for the write and the rest is saved as credit ✓
> > - the saved credit pays for the copying when the array is next resized ✓
>
>
> ### Question 23-4
> State what happens to the load factor and to the expected search cost when a chained table with n keys doubles its number of slots. [2]
>
> > [!mine]- Mark scheme
> > - the load factor halves ✓
> > - the expected chain length halves, so searches are quicker ✓
>
>
> ### Question 23-5
> Why does doubling give cheap appends while adding a fixed amount does not? [2]
>
> > [!mine]- Model answer
> > With doubling the copies form a geometric series, which adds up to less than 2n. With a fixed increase they form an arithmetic series, which adds up to about n squared.
>
>
> ### Question 23-6
> Why is a dynamic array halved only when it is a quarter full? [2]
>
> > [!mine]- Model answer
> > If it were halved at half full, adding and removing one item at the boundary could copy the whole array each time. Waiting leaves room for many operations between copies.
>
>
> ### Question 23-7
> Why can a key not simply be removed from an open addressing table? [2]
>
> > [!mine]- Model answer
> > Other keys may have been placed later in the same probe sequence. An empty slot would make a search for them stop too early.
>
>
> ### Question 23-8
> Why does linear probing do well in practice despite clustering? [2]
>
> > [!mine]- Model answer
> > The slots it checks are next to each other in memory, so they are often already in the cache. At a moderate load factor the runs are short.
>
>
> ### Question 23-9
> Why does a server use a random seed in its hash function? [2]
>
> > [!mine]- Model answer
> > An attacker who knows the function can send many keys that land in the same slot, which makes every operation slow. A secret random choice makes such keys hard to find.
>
>
> ### Question 23-10
> True or false? Every hash table search takes constant time in the worst case. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** The worst case is linear, when all keys fall in one slot. Constant time is the expected cost.
>
>
> ### Question 23-11
> True or false? The load factor of a chained table can be greater than 1. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Each slot can hold more than one key.
>
>
> ### Question 23-12
> True or false? Amortised analysis relies on random inputs. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It is a worst-case bound on the total cost of a sequence.
>
>
> ### Question 23-13
> True or false? Growing an array by a factor of 1.5 also gives constant amortised appends. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Any constant factor above 1 gives a geometric series.
>
>
> ### Question 23-14
> True or false? Two equal keys must always have the same hash value. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Otherwise a search could look in the wrong slot.
>
>
> ### Question 23-15
> True or false? A perfect choice of fixed hash function prevents collisions for every set of keys. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** With more possible keys than slots, some set of keys always collides.
>
>
> ### Question 23-16
> True or false? Scanning an array and a linked list of the same length take the same time in practice. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Both are linear, but the array is usually much faster because of caching.
>
>
> ### Question 23-17
> A dynamic array starts empty with capacity 1. When an append finds it full, its capacity is multiplied by 2 and every item is copied. How many item copies are made in total during 153 appends? [3]
>
> > [!mine]- Worked answer
> > It is full when it holds 1, 2, 4, 8, 16, 32, 64, 128 items and another is appended.
> > Copies: 1 + 2 + 4 + 8 + 16 + 32 + 64 + 128.
> > The total is 255.
> > **Answer: $255$**
>
>
> ### Question 23-18
> An array starts empty with 20 slots. When an append finds it full, it is copied into a new array with 20 more slots. How many item copies are made in total during 186 appends? [3]
>
> > [!mine]- Worked answer
> > Copies happen at sizes 20, 40, ..., 180, which is 9 times.
> > The total is 20 × (1 + 2 + ... + 9) = 20 × 45.
> > That is 900 copies.
> > **Answer: $900$**
>
>
> ### Question 23-19
> A binary counter starts at 0 and 1 is added 56 times. How many bit changes are there in total? [3]
>
> > [!mine]- Worked answer
> > The lowest bit changes every time, the next every 2nd time, the next every 4th time, and so on.
> > 56 + 28 + 14 + 7 + 3 + 1.
> > The total is 109, which is less than 2 × 56 = 112.
> > **Answer: $109$**
>
>
> ### Question 23-20
> A hash table has 10 slots numbered from 0, uses h(k) = k mod 10 and handles collisions with linear probing (the next slot, wrapping round). The keys 91, 82, 80, 26, 39, 66, 94, 50 are inserted in that order into an empty table. How many slots are looked at in a successful search for 50, including the slot where it is found? [3]
>
> > [!mine]- Worked answer
> > 91 mod 10 = 1: slot 1 is free.
> > 82 mod 10 = 2: slot 2 is free.
> > 80 mod 10 = 0: slot 0 is free.
> > 26 mod 10 = 6: slot 6 is free.
> > 39 mod 10 = 9: slot 9 is free.
> > 66 mod 10 = 6, placed in slot 7 after 2 probes.
> > 94 mod 10 = 4: slot 4 is free.
> > 50 mod 10 = 0, placed in slot 3 after 4 probes.
> > The search looks at 4 slots.
> > **Answer: $4$**
>
>
> ### Question 23-21
> A hash table with chaining has 9 slots and uses h(k) = k mod 9. The keys 18, 69, 19, 100, 82, 31, 74, 110, 93 are inserted. How many pairs of keys collide (have the same slot)? [3]
>
> > [!mine]- Worked answer
> > Slot 0: 18.
> > Slot 1: 19, 100, 82.
> > Slot 2: 74, 110.
> > Slot 3: 93.
> > Slot 4: 31.
> > Slot 6: 69.
> > A chain of length L contains L(L - 1)/2 colliding pairs.
> > The total is 4 pairs.
> > **Answer: $4$**
>
>
> ### Question 23-22
> A hash table with open addressing has 50 slots and holds 40 keys. Use the uniform hashing bound $1/(1-\alpha)$ to find the greatest expected number of probes in an unsuccessful search, to 3 significant figures. [2]
>
> > [!mine]- Worked answer
> > $\alpha = 40/50 = 0.8$.
> > 1 ÷ (1 - 0.8) = 5.
> > **Answer: $5$**
>
>
> ### Question 23-23
> A string hash starts with h = 0. For each character in turn it sets h = (h × 5 + v) mod 13, where v is 1 for a, 2 for b, and so on. What is the hash of "caad"? [3]
>
> > [!mine]- Worked answer
> > c: (0 × 5 + 3) mod 13 = 3.
> > a: (3 × 5 + 1) mod 13 = 3.
> > a: (3 × 5 + 1) mod 13 = 3.
> > d: (3 × 5 + 4) mod 13 = 6.
> > **Answer: $6$**
>
>
> ### Question 23-24
> A dynamic array starts empty with capacity 1. When an append finds it full, its capacity is multiplied by 3. What is its capacity after 511 appends? [2]
>
> > [!mine]- Worked answer
> > The capacity takes the values 1, 3, 9, 27, 81, 243, 729.
> > The first that is at least 511 is 729.
> > **Answer: $729$**
>
>
> ### Question 23-25
> An array starts empty with 20 slots. When an append finds it full, it is copied into a new array with 20 more slots. How many item copies are made in total during 273 appends? [3]
>
> > [!mine]- Worked answer
> > Copies happen at sizes 20, 40, ..., 260, which is 13 times.
> > The total is 20 × (1 + 2 + ... + 13) = 20 × 91.
> > That is 1820 copies.
> > **Answer: $1{,}820$**
>
>
> ### Question 23-26
> A binary counter holds 167, which is 10100111 in binary. How many bits change when 1 is added? Count a new leading 1 as a change. [2]
>
> > [!mine]- Worked answer
> > 167 + 1 = 168, which is 10101000.
> > The trailing 1s become 0 and the next 0 becomes 1.
> > 4 bits change.
> > **Answer: $4$**
>
>
> ### Question 23-27
> A hash table has 10 slots numbered from 0, uses h(k) = k mod 10 and handles collisions with linear probing (the next slot, wrapping round). The keys 10, 22, 11, 37, 91, 47 are inserted in that order into an empty table. How many slots are looked at in a successful search for 47, including the slot where it is found? [3]
>
> > [!mine]- Worked answer
> > 10 mod 10 = 0: slot 0 is free.
> > 22 mod 10 = 2: slot 2 is free.
> > 11 mod 10 = 1: slot 1 is free.
> > 37 mod 10 = 7: slot 7 is free.
> > 91 mod 10 = 1, placed in slot 3 after 3 probes.
> > 47 mod 10 = 7, placed in slot 8 after 2 probes.
> > The search looks at 2 slots.
> > **Answer: $2$**
>
>
> ### Question 23-28
> A hash table with chaining has 5 slots and uses h(k) = k mod 5. The keys 58, 19, 48, 83, 27, 111, 88, 52, 110, 44, 98 are inserted. How many pairs of keys collide (have the same slot)? [3]
>
> > [!mine]- Worked answer
> > Slot 0: 110.
> > Slot 1: 111.
> > Slot 2: 27, 52.
> > Slot 3: 58, 48, 83, 88, 98.
> > Slot 4: 19, 44.
> > A chain of length L contains L(L - 1)/2 colliding pairs.
> > The total is 12 pairs.
> > **Answer: $12$**
>
>
> ### Question 23-29
> A hash table with open addressing has 128 slots and holds 76 keys. Use the uniform hashing bound $1/(1-\alpha)$ to find the greatest expected number of probes in an unsuccessful search, to 3 significant figures. [2]
>
> > [!mine]- Worked answer
> > $\alpha = 76/128 = 0.5938$.
> > 1 ÷ (1 - 0.5938) = 2.462.
> > **Answer: $2.462$**
>
>
> ### Question 23-30
> A string hash starts with h = 0. For each character in turn it sets h = (h × 3 + v) mod 97, where v is 1 for a, 2 for b, and so on. What is the hash of "baf"? [3]
>
> > [!mine]- Worked answer
> > b: (0 × 3 + 2) mod 97 = 2.
> > a: (2 × 3 + 1) mod 97 = 7.
> > f: (7 × 3 + 6) mod 97 = 27.
> > **Answer: $27$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
