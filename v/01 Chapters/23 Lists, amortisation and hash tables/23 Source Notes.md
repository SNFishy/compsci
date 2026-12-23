---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 23
page: "source"
tags: ["oc/ch23", "oc/source"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 23"]]})
```

> [!tabs]
> **Source** [[23 Simple Notes|Simple]] [[23 Derivations|Proofs]] [[23 Flashcards|Flashcards]] [[23 Practice Questions|Questions]] [[23 Exam Paper|Paper]] [[23 Definitions|Defs]] [[23 Equations|Eqns]] [[22 Source Notes|◀ 22]] [[24 Source Notes|24 ▶]]

# 23 · Lists, amortisation and hash tables

> [!lede]
> The full notes for chapter 23, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 23 · Source Notes
> Written for this site from a typical UK first-year data structures course; read alongside *Open Data Structures* (Morin) and *Foundations of Computer Science* (Aho, Ullman), with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 23, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 23})
```

## Contents
[[#23.1 Arrays and linked lists|23.1]] · [[#23.2 Dynamic arrays|23.2]] · [[#23.3 Amortised analysis|23.3]] · [[#23.4 Hash functions and chaining|23.4]] · [[#23.5 Open addressing|23.5]] · [[#23.6 Choosing hash functions|23.6]]

## 23.1 Arrays and linked lists

> [!sec]- Read 23.1
> An **abstract data type** says what operations a structure offers. A data structure says how they are carried out. The list type can be built in two main ways.
>
> An **array** stores its items next to each other in memory, so item $i$ is at address `base + i * size` and is reached in $\Theta(1)$ time. Inserting in the middle means shifting everything after it.
>
> A **linked list** stores each item in a node with a pointer to the next one. Adding or removing at a known node takes constant time, but reaching item $i$ means following $i$ pointers. A **doubly linked list** also stores a pointer to the previous node, so a known node can be removed in $\Theta(1)$ time.
>
> | Operation | Array | Doubly linked list |
> |---|---|---|
> | Get item $i$ | $\Theta(1)$ | $\Theta(\min(i, n - i) + 1)$ |
> | Insert at the front | $\Theta(n)$ | $\Theta(1)$ |
> | Insert at the end | $\Theta(1)$ if there is room | $\Theta(1)$ with a tail pointer |
> | Insert after a known node or index | $\Theta(n)$ worst case | $\Theta(1)$ |
> | Extra memory per item | none, but some unused space | two pointers |
>
> Asymptotic cost is not the whole story. A processor loads memory in blocks (cache lines), so scanning an array is far faster than following pointers scattered around memory, although both are $\Theta(n)$. This is called **locality of reference**. In practice arrays win for most tasks, and linked lists are used when nodes must be moved or removed without searching, as in a least recently used cache.
>
> A **sentinel node** is a dummy node placed at the ends of a linked list. It removes the special cases for empty lists and for the first and last items, so the code is shorter and has fewer errors.


## 23.2 Dynamic arrays

> [!sec]- Read 23.2
> A **dynamic array** is an array that replaces itself with a larger one when it is full. Python's `list` works this way. The structure keeps a **capacity** (slots available) and a size (slots used). To append to a full array, allocate a larger block, copy every item across, and then add the new item.
>
> How much larger should it be? Compare two rules for $n$ appends, counting the items copied:
>
> - Add 100 slots each time: copies are $100 + 200 + 300 + \dots$, which is $\Theta(n^2)$.
> - Double the size each time: copies are $1 + 2 + 4 + \dots$, which is less than $2n$.
>
> ```python
> def copies(n, grow):
>     cap, size, copied = 1, 0, 0
>     for _ in range(n):
>         if size == cap:
>             copied += size
>             cap = grow(cap)
>         size += 1
>     return copied
>
> print(copies(10000, lambda c: 2 * c))     # 16383
> print(copies(10000, lambda c: c + 100))   # 495100
> ```
>
> Any growth factor greater than 1 gives $\Theta(n)$ copies in total. With factor $r$ the total is at most about $\frac{r}{r-1}n$. A smaller factor wastes less memory but copies more often. CPython uses a factor of about 1.125.
>
> > [!example] Copies for 17 appends, starting with capacity 1 and doubling
> > The array is full at sizes 1, 2, 4, 8 and 16.
> > The items copied are $1 + 2 + 4 + 8 + 16 = 31$.
> > That is less than $2 \times 17 = 34$. The new capacity is 32.
>
> To shrink safely, halve the capacity only when the array is one quarter full. If it were halved at half full, a series of appends and removals at the boundary would copy the whole array every time.


## 23.3 Amortised analysis

> [!sec]- Read 23.3
> **Amortised cost** is the average cost per operation over the worst possible sequence of operations. It is not an average over random inputs: no probability is involved, and the bound is a guarantee for the whole sequence. There are three standard methods.
>
> **Aggregate method.** Bound the total cost $T(n)$ of any $n$ operations and divide by $n$. For appends with doubling, $n$ writes plus fewer than $2n$ copies is less than $3n$, so the amortised cost is $O(1)$.
>
> **Accounting method.** Charge each operation a fixed amount. Cheap operations save credit, which pays for later expensive ones, and the credit must never go below zero. For appends, charge 3: one pays for the write, one pays to move this item at the next resize, and one pays to move an older item that has already used its credit.
>
> **Potential method.** Define a **potential function** $\Phi$ of the state of the structure, with $\Phi_0 = 0$ and $\Phi_i \ge 0$. The amortised cost of operation $i$ is
> $$ \hat{c}_i = c_i + \Phi_i - \Phi_{i-1}. $$
> The sum telescopes, so the total real cost is at most the total amortised cost.
>
> > [!example] A binary counter
> > Adding 1 to a binary counter flips all the trailing 1s to 0 and then one 0 to 1. The worst case for $k$ bits is $k$ flips.
> > Let $\Phi$ be the number of 1s in the counter, starting at 0.
> > If there are $t$ trailing 1s, the real cost is $t + 1$, and $\Phi$ changes by $1 - t$.
> > The amortised cost is $(t + 1) + (1 - t) = 2$.
> > So $n$ increments from zero make fewer than $2n$ flips, not $nk$. (If the counter overflows, the cost is only smaller.)
>
> An amortised bound still allows a single slow operation. In a real-time system, one append that copies a million items may be unacceptable, even though the average is constant.


## 23.4 Hash functions and chaining

> [!sec]- Read 23.4
> A **hash table** stores keys in an array of $m$ slots, putting key $k$ in slot $h(k)$. A **hash function** $h$ must be quick to compute, must always give the same result for equal keys, and should spread keys evenly. A **collision** happens when two different keys get the same slot. Collisions cannot be avoided when there are more possible keys than slots, so every table needs a way to handle them.
>
> In **separate chaining**, each slot holds a list of all the keys that hash there. The **load factor** is $\alpha = n/m$, the average number of keys per slot.
>
> ```python
> class ChainedMap:
>     def __init__(self, m=8):
>         self.slots, self.n = [[] for _ in range(m)], 0
>
>     def put(self, key, value):
>         chain = self.slots[hash(key) % len(self.slots)]
>         for pair in chain:
>             if pair[0] == key:
>                 pair[1] = value
>                 return
>         chain.append([key, value])
>         self.n += 1
>         if self.n > 0.75 * len(self.slots):
>             old = [p for c in self.slots for p in c]
>             self.__init__(2 * len(self.slots))
>             for k, v in old:
>                 self.put(k, v)
>
>     def get(self, key):
>         for k, v in self.slots[hash(key) % len(self.slots)]:
>             if k == key:
>                 return v
>         raise KeyError(key)
>
> d = ChainedMap()
> for i in range(100):
>     d.put(i, i * i)
> print(d.get(12), d.n, len(d.slots))   # 144 100 256
> ```
>
> Assume **simple uniform hashing**: each key is equally likely to go to any slot, independently of the others. An unsuccessful search looks through one whole chain, of expected length $\alpha$. So the expected cost is $\Theta(1 + \alpha)$. If the table is resized to keep $\alpha$ below a constant, this is $\Theta(1)$. Resizing means **rehashing** every key, because the slot depends on $m$, and like an array resize it has $O(1)$ amortised cost.
>
> The worst case is still $\Theta(n)$, when every key lands in one slot.


## 23.5 Open addressing

> [!sec]- Read 23.5
> In **open addressing** all keys live in the array itself, so $\alpha \le 1$. If a slot is taken, a **probe sequence** gives the next slots to try.
>
> | Method | Slot for probe $i$ (all mod $m$) | Remarks |
> |---|---|---|
> | Linear probing | $h(k) + i$ | good use of the cache, but suffers from primary clustering |
> | Quadratic probing | $h(k) + c_1 i + c_2 i^2$ | avoids primary clustering, but may not visit every slot |
> | Double hashing | $h_1(k) + i\,h_2(k)$ | spreads well, needs $h_2(k)$ to have no common factor with $m$ |
>
> **Primary clustering** means that long runs of full slots tend to grow, because a key that hashes anywhere in the run is added to its end.
>
> > [!example] Linear probing with $m = 7$ and $h(k) = k \bmod 7$
> > Insert 10, 24, 5, 17 in that order.
> > 10 mod 7 = 3: slot 3. 24 mod 7 = 3: taken, so slot 4.
> > 5 mod 7 = 5: slot 5. 17 mod 7 = 3: slots 3, 4 and 5 are taken, so slot 6.
> > The table is: slot 3 = 10, slot 4 = 24, slot 5 = 5, slot 6 = 17. Searching for 17 takes 4 probes.
>
> **Deletion needs care.** If 24 were simply removed, a search for 17 would stop at the empty slot 4 and wrongly report that it is missing. The usual fix is a **tombstone**, a mark that means "deleted: keep searching, but this slot can be reused". Too many tombstones make searches slow, so the table is rebuilt from time to time.
>
> If every probe sequence is equally likely (uniform hashing) and $\alpha < 1$, the expected number of probes in an unsuccessful search is at most $1/(1-\alpha)$. At $\alpha = 0.5$ that is 2, and at $\alpha = 0.9$ it is 10. Linear probing is worse at high load: Knuth showed that an unsuccessful search takes about $\frac{1}{2}\left(1 + \frac{1}{(1-\alpha)^2}\right)$ probes, which is 2.5 at $\alpha = 0.5$ and 50.5 at $\alpha = 0.9$. So tables with open addressing are resized earlier, often at $\alpha$ between a half and three quarters.


## 23.6 Choosing hash functions

> [!sec]- Read 23.6
> For integer keys, the **division method** uses $h(k) = k \bmod m$. Avoid $m = 2^p$ unless the bits are well mixed first, because it uses only the lowest $p$ bits. A prime that is not close to a power of 2 is a common choice. For strings, a **polynomial hash** treats the characters as digits in some base $B$, computed with one multiplication per character:
>
> $$ h(s) = \big(\cdots((s_0 B + s_1)B + s_2)B + \cdots\big) \bmod p. $$
>
> Adding the character codes is a poor choice, since it gives "stop", "pots" and "spot" the same value.
>
> For any fixed hash function, an attacker who knows it can choose keys that all collide, turning $\Theta(1)$ operations into $\Theta(n)$ and slowing a server to a halt. **Universal hashing** picks the function at random from a family $H$ in which, for any two different keys $x$ and $y$, $\Pr_{h \in H}[h(x) = h(y)] \le 1/m$. A standard family, for a prime $p$ larger than every key, is
> $$ h_{a,b}(k) = ((ak + b) \bmod p) \bmod m, \qquad 1 \le a < p,\ 0 \le b < p. $$
>
> The expected number of other keys that collide with a given key is then at most $(n-1)/m$, by linearity of expectation. This holds for every set of keys, not only for random ones: the chance is in our choice, not in the data. Python takes similar care, and mixes a random secret into the hash of strings each time it starts.
>
> A hash table is not always the best choice. It keeps no order, so it cannot find the smallest key, the next key or a range of keys quickly. A balanced tree does those in $\Theta(\log n)$ time with a worst-case guarantee. Keys must also not change while they are in the table, which is why Python does not allow a list as a dictionary key.

## Key Terms

[[23 Definitions#Linked list|linked list]], [[23 Definitions#Dynamic array|dynamic array]], [[23 Definitions#Capacity|capacity]], [[23 Definitions#Amortised cost|amortised cost]], [[23 Definitions#Potential function|potential function]], [[23 Definitions#Hash function|hash function]], [[23 Definitions#Collision|collision]], [[23 Definitions#Separate chaining|separate chaining]], [[23 Definitions#Open addressing|open addressing]], [[23 Definitions#Load factor|load factor]], [[23 Definitions#Primary clustering|primary clustering]], [[23 Definitions#Tombstone|tombstone]], [[23 Definitions#Rehashing|rehashing]], [[23 Definitions#Universal hashing|universal hashing]]

## Summary

How the everyday containers behind Python's list and dict are built, and why their operations are fast on average.

---
Worked problems are in [[23 Practice Questions]] and the chapter paper is [[23 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 23})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 23, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
