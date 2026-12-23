---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 12
page: "source"
tags: ["oc/ch12", "oc/source"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 12"]]})
```

> [!tabs]
> **Source** [[12 Simple Notes|Simple]] [[12 Derivations|Proofs]] [[12 Flashcards|Flashcards]] [[12 Practice Questions|Questions]] [[12 Exam Paper|Paper]] [[12 Definitions|Defs]] [[12 Equations|Eqns]] [[11 Source Notes|◀ 11]] [[13 Source Notes|13 ▶]]

# 12 · Data structures

> [!lede]
> The full notes for chapter 12, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 12 · Source Notes
> Written for this site from the AQA and OCR A-level Computer Science specifications; read alongside *Open Data Structures* (Morin) and Isaac Computer Science, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 12, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 12})
```

## Contents
[[#12.1 Arrays, records and tuples|12.1]] · [[#12.2 Stacks|12.2]] · [[#12.3 Queues|12.3]] · [[#12.4 Linked lists|12.4]] · [[#12.5 Dictionaries and hash tables|12.5]] · [[#12.6 Vectors|12.6]] · [[#12.7 Choosing a structure|12.7]]

## 12.1 Arrays, records and tuples

> [!sec]- Read 12.1
> A **data structure** is a way of organising data so that it can be used efficiently. The simplest is the array: items of the same type in one continuous block of memory. Because every item is the same size, the address of any one can be calculated straight away as start + index × size.
>
> > [!example] Finding an item in memory
> > An array of 4-byte integers starts at address 2000. Where is index 6?
> > $2000 + 6 \times 4 = 2024$.
> > For a 2D array with 10 columns stored row by row, item [3][4] is at position $3 \times 10 + 4 = 34$, so its address is $2000 + 34 \times 4 = 2136$.
>
> A **record** groups related fields, which may have different types, under one name. A pupil record might have a name, a date of birth and a mark. A **tuple** is an ordered collection that cannot be changed once created. A **list** is an ordered collection that can grow and shrink, and may hold mixed types.
>
> A **static data structure** has a fixed size that is set when it is created. A **dynamic data structure** can grow and shrink while the program runs, taking memory from an area called the heap.
>
> | | Static | Dynamic |
> |---|---|---|
> | Size | fixed | changes as needed |
> | Memory | may be wasted if not full | only what is needed, plus pointers |
> | Access | fast, by index | may have to follow pointers |
> | Danger | runs out of space | may use up all the memory |
>
> An **abstract data type** describes what operations a structure offers and not how they are carried out. Stacks and queues are abstract data types: either can be built from an array or from linked nodes, and the program using it cannot tell the difference.


## 12.2 Stacks

> [!sec]- Read 12.2
> A **stack** is a last in, first out (LIFO) structure: the item added most recently is the first to be removed, like a pile of plates. All the work is done at one end, called the top.
>
> The operations are `push` (add to the top), `pop` (remove and return the top item), `peek` (look at the top item without removing it), `isEmpty` and `isFull`. Pushing onto a full stack is an overflow error and popping an empty stack is an **underflow** error, so always check first.
>
> ```python
> class Stack:
>     def __init__(self, size):
>         self.items = [None] * size
>         self.top = -1                 # -1 means empty
>     def push(self, x):
>         if self.top == len(self.items) - 1:
>             raise OverflowError("stack full")
>         self.top += 1
>         self.items[self.top] = x
>     def pop(self):
>         if self.top == -1:
>             raise IndexError("stack empty")
>         self.top -= 1
>         return self.items[self.top + 1]
>
> s = Stack(4)
> for ch in "ABC":
>     s.push(ch)
> print(s.pop(), s.pop(), s.top)    # C B 0
> ```
>
> Popping does not need to wipe the old value. Moving the **stack pointer** down is enough, because the next push will overwrite it.
>
> Stacks are used for subroutine calls, for undo, for a browser's back button and for reversing a sequence. They also evaluate **reverse Polish notation** (postfix), which AQA covers, where the operator comes after its operands and no brackets are needed.
>
> > [!example] Evaluating 6 2 − 3 ×
> > Read from the left. Push 6, push 2.
> > At −, pop 2 and then 6, and push $6 - 2 = 4$.
> > Push 3. At ×, pop 3 and 4, and push $4 \times 3 = 12$.
> > The one value left, 12, is the answer. In ordinary infix it is $(6 - 2) \times 3$.


## 12.3 Queues

> [!sec]- Read 12.3
> A **queue** is a first in, first out (FIFO) structure: items join at the rear and leave from the front. The operations are `enqueue`, `dequeue`, `isEmpty` and `isFull`. Queues are used for print jobs, key presses, scheduling and breadth-first search.
>
> A **linear queue** held in an array has a problem. As items leave, the front pointer moves along and the space behind it is never used again. Moving every item forward at each dequeue would work, but it is slow.
>
> A **circular queue** solves this by letting the pointers wrap round to the start of the array, using `(pointer + 1) MOD size`. The space freed at the front can then be used again.
>
> ```python
> class CircularQueue:
>     def __init__(self, size):
>         self.data = [None] * size
>         self.front, self.count = 0, 0
>     def enqueue(self, x):
>         if self.count == len(self.data):
>             return False
>         rear = (self.front + self.count) % len(self.data)
>         self.data[rear] = x
>         self.count += 1
>         return True
>     def dequeue(self):
>         if self.count == 0:
>             return None
>         x = self.data[self.front]
>         self.front = (self.front + 1) % len(self.data)
>         self.count -= 1
>         return x
>
> q = CircularQueue(3)
> for x in "PQR": q.enqueue(x)
> print(q.enqueue("S"), q.dequeue())   # False P
> q.enqueue("S")
> print(q.data)                        # ['S', 'Q', 'R']
> ```
>
> Keeping a count avoids confusion, since with pointers alone a full queue and an empty one can look the same.
>
> In a **priority queue** each item has a priority, and the item with the highest priority leaves first. Items of equal priority leave in the order they arrived. It can be made by inserting each new item in its proper place, or with a heap (chapter 24).


## 12.4 Linked lists

> [!sec]- Read 12.4
> A **linked list** is a dynamic structure made of nodes, each of which holds an item of data and a pointer to the next node. A **pointer** is a value that gives the location of another item. A start (head) pointer shows where the list begins, and the last node has a null pointer, which marks the end. Linked lists are named in the OCR specification.
>
> The nodes can be anywhere in memory, so inserting or deleting an item only changes pointers and nothing has to be shuffled along. The drawback is that there is no direct access: to reach the 50th item you must follow 49 pointers from the first.
>
> > [!example] A linked list held in a table
> >
> > | Index | Data | Next |
> > |---|---|---|
> > | 0 | Cat | 3 |
> > | 1 | Ant | 2 |
> > | 2 | Bee | 0 |
> > | 3 | Dog | null |
> >
> > Start = 1. Follow the pointers: Ant (1), Bee (2), Cat (0), Dog (3). The items come out in alphabetical order, although they are not stored in it.
> > To insert "Cow" at index 4, between Cat and Dog: set the pointer of node 4 to 3, and then set the pointer of node 0 to 4.
>
> The order of those two steps matters. If Cat's pointer were changed first without a copy being kept, the link to Dog would be lost.
>
> To delete Bee, set Ant's pointer to 0. Bee's data is still in the table, but nothing points to it, so its space can be added to a list of free nodes.
>
> ```python
> data = ["Cat", "Ant", "Bee", "Dog"]
> nxt = [3, 2, 0, None]
> p, out = 1, []
> while p is not None:
>     out.append(data[p])
>     p = nxt[p]
> print(out)     # ['Ant', 'Bee', 'Cat', 'Dog']
> ```


## 12.5 Dictionaries and hash tables

> [!sec]- Read 12.5
> A **dictionary** is a collection of key-value pairs in which a value is found by its key. For example, a dictionary could map each word in a text to the number of times it occurs. Python has them built in, as `{"cat": 3}`.
>
> Dictionaries are usually implemented with a **hash table**, which is an array in which the position of each item is calculated from its key by a hash function. To look for a key, apply the function again and go straight to that position, so on average the time does not depend on how many items there are.
>
> A **collision** occurs when two different keys give the same position. Two ways of dealing with it are:
> - **Open addressing**: try the next position, and the next, until a free one is found (linear probing).
> - **Chaining**: each position holds a list of all the items that hashed there.
>
> > [!example] Linear probing
> > The table has 7 positions and the hash function is key MOD 7. Insert 15, 23, 8, 36.
> > $15 \bmod 7 = 1$, so 15 goes in 1. $23 \bmod 7 = 2$, so 23 goes in 2.
> > $8 \bmod 7 = 1$, which is taken. Position 2 is taken too, so 8 goes in 3.
> > $36 \bmod 7 = 1$. Positions 1, 2 and 3 are taken, so 36 goes in 4.
>
> The **load factor** is the number of items divided by the number of positions. As it rises, collisions become frequent and the table slows down. The answer is **rehashing**: make a larger table and insert every item again with a new hash function, because the positions depend on the size.
>
> A good hash function is quick to calculate, uses the whole table and spreads the keys evenly.


## 12.6 Vectors

> [!sec]- Read 12.6
> AQA includes vectors as a data structure. A **vector** can be seen as a list of numbers, as an arrow with a size and direction, or as a function from positions to values. In code a vector is usually a one-dimensional array, but a dictionary is better when most of the values are 0.
>
> The operations needed are:
> - **Vector addition** adds matching components and has the effect of a translation: $[2, 3] + [4, -1] = [6, 2]$.
> - **Scalar multiplication** multiplies every component by the same number and has the effect of scaling: $3 \times [2, 5] = [6, 15]$.
> - The **dot product** multiplies matching components and adds the results, giving a single number.
>
> $$ u \cdot v = u_1 v_1 + u_2 v_2 + \cdots + u_n v_n $$
>
> The dot product gives the angle between two vectors through $\cos\theta = \dfrac{u \cdot v}{\lvert u \rvert \lvert v \rvert}$, and a dot product of 0 means that they are perpendicular.
>
> > [!example] Using the dot product
> > $u = [3, 4]$ and $v = [4, 3]$.
> > $u \cdot v = 3 \times 4 + 4 \times 3 = 24$.
> > Both have length $\sqrt{9 + 16} = 5$.
> > $\cos\theta = 24 \div 25 = 0.96$, so the angle is about $16.3°$.
>
> A **convex combination** of two vectors is $\alpha u + \beta v$ where $\alpha, \beta \geq 0$ and $\alpha + \beta = 1$. It always lies on the straight line between the ends of $u$ and $v$.
>
> ```python
> def dot(u, v):
>     return sum(a * b for a, b in zip(u, v))
>
> print(dot([3, 4], [4, 3]), dot([1, 2], [-2, 1]))   # 24 0
> ```


## 12.7 Choosing a structure

> [!sec]- Read 12.7
> Ask which operations the program performs most often, and whether the amount of data is known in advance.
>
> | Structure | Find by position | Find by value | Insert or delete |
> |---|---|---|---|
> | Array | very fast | search needed | slow, as items must move |
> | Linked list | slow, follow the pointers | search needed | fast once the place is found |
> | Hash table | not meaningful | fast on average | fast on average |
> | Stack or queue | only the end | not intended | fast at the ends |
>
> > [!example] Three quick decisions
> > An undo feature: the last action is reversed first, so use a stack.
> > A set of 200 daily temperatures read by day number: the size is fixed and access is by index, so use an array.
> > A set of customer accounts looked up by email address: search is by key, so use a hash table.
>
> The wrong choice shows only when the data grows. Removing the first item of an array of 10 costs nothing noticeable, but doing so repeatedly with a million items means moving nearly a million values each time.
>
> Structures are often combined. A hash table with chaining is an array of linked lists. A round robin scheduler uses a queue of records. A graph can be stored as a dictionary of lists, as you will see in chapter 14.
>
> When you justify a choice in an exam, always name the property and link it to the task. "A queue, because it is FIFO, so print jobs come out in the order they were sent" earns the marks; "a queue because it is best" does not.

## Key Terms

[[12 Definitions#Abstract data type|abstract data type]], [[12 Definitions#Static data structure|static data structure]], [[12 Definitions#Dynamic data structure|dynamic data structure]], [[12 Definitions#Record|record]], [[12 Definitions#Tuple|tuple]], [[12 Definitions#Stack|stack]], [[12 Definitions#Queue|queue]], [[12 Definitions#Circular queue|circular queue]], [[12 Definitions#Priority queue|priority queue]], [[12 Definitions#Pointer|pointer]], [[12 Definitions#Linked list|linked list]], [[12 Definitions#Hash table|hash table]], [[12 Definitions#Collision|collision]], [[12 Definitions#Dot product|dot product]]

## Summary

The way data is arranged decides which operations are quick, so choosing the right structure is often the most important design decision.

---
Worked problems are in [[12 Practice Questions]] and the chapter paper is [[12 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 12})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 12, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
