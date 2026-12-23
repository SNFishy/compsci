---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 12
page: "flashcards"
tags: ["oc/ch12", "oc/flashcards"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 12"]]})
```

> [!tabs]
> [[12 Source Notes|Source]] [[12 Simple Notes|Simple]] [[12 Derivations|Proofs]] **Flashcards** [[12 Practice Questions|Questions]] [[12 Exam Paper|Paper]] [[12 Definitions|Defs]] [[12 Equations|Eqns]] [[11 Flashcards|◀ 11]] [[13 Flashcards|13 ▶]]

# 12 · Flashcards

> [!lede]
> 84 flashcards for chapter 12. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch12/definitions
Define: Abstract data type::A description of a structure by the operations it offers, not by how they are carried out.
Define: Static data structure::A data structure whose size is fixed when it is created.
Define: Dynamic data structure::A data structure that can grow and shrink while the program is running.
Define: Record::A group of related fields, which may have different data types, stored under one name.
Define: Tuple::An ordered collection of items that cannot be changed after it is created.
Define: Stack::A last in, first out structure in which items are added and removed at the top.
Define: Queue::A first in, first out structure in which items join at the rear and leave from the front.
Define: Circular queue::A queue held in an array whose pointers wrap round to the start when they pass the end.
Define: Priority queue::A queue in which the item with the highest priority leaves first.
Define: Pointer::A value that gives the location of another item of data.
Define: Linked list::A dynamic structure of nodes, each holding data and a pointer to the next node.
Define: Hash table::An array in which the position of an item is calculated from its key by a hash function.
Define: Collision::The event in which two different keys are given the same position by a hash function.
Define: Dot product::The sum of the products of matching components of two vectors, which is a single number.

## Name the term
#flashcards/oc/ch12/terms
Which term means: A description of a structure by the operations it offers, not by how they are carried out.::Abstract data type
Which term means: A data structure whose size is fixed when it is created.::Static data structure
Which term means: A data structure that can grow and shrink while the program is running.::Dynamic data structure
Which term means: A group of related fields, which may have different data types, stored under one name.::Record
Which term means: An ordered collection of items that cannot be changed after it is created.::Tuple
Which term means: A last in, first out structure in which items are added and removed at the top.::Stack
Which term means: A first in, first out structure in which items join at the rear and leave from the front.::Queue
Which term means: A queue held in an array whose pointers wrap round to the start when they pass the end.::Circular queue
Which term means: A queue in which the item with the highest priority leaves first.::Priority queue
Which term means: A value that gives the location of another item of data.::Pointer
Which term means: A dynamic structure of nodes, each holding data and a pointer to the next node.::Linked list
Which term means: An array in which the position of an item is calculated from its key by a hash function.::Hash table
Which term means: The event in which two different keys are given the same position by a hash function.::Collision
Which term means: The sum of the products of matching components of two vectors, which is a single number.::Dot product

## Equations
#flashcards/oc/ch12/equations
State the formula for: Address of an array item::$A_i = B + i \times s$
In $A_i = B + i \times s$, what does each symbol mean?::$A_i$ = address of the item with index $i$, $B$ = address of the first item, $i$ = index counting from 0, $s$ = size of one item in bytes
When do you use: Address of an array item?::Use to explain why arrays give direct access.
State the formula for: Circular pointer::$p' = (p + 1) \bmod m$
In $p' = (p + 1) \bmod m$, what does each symbol mean?::$p'$ = new pointer, $p$ = old pointer, $m$ = number of positions in the array
When do you use: Circular pointer?::Use for the front and rear of a circular queue, and for linear probing.
State the formula for: Load factor::$L = \frac{n}{m}$
In $L = \frac{n}{m}$, what does each symbol mean?::$L$ = load factor, $n$ = number of items stored, $m$ = number of positions
When do you use: Load factor?::Use for judging when to rehash. A high value means more collisions with open addressing.
State the formula for: Dot product and angle::$u \cdot v = \sum_{i=1}^{n} u_i v_i \qquad \cos\theta = \frac{u \cdot v}{\lvert u \rvert \, \lvert v \rvert}$
In $u \cdot v = \sum_{i=1}^{n} u_i v_i \qquad \cos\theta = \frac{u \cdot v}{\lvert u \rvert \, \lvert v \rvert}$, what does each symbol mean?::$u$ = first vector, $v$ = second vector, $n$ = number of components, $\theta$ = angle between the vectors
When do you use: Dot product and angle?::Use for finding the angle between two vectors (AQA). The value 0 means a right angle.

## Key facts
#flashcards/oc/ch12/facts
What does LIFO mean and which structure uses it?::Last in, first out: a stack.
What does FIFO mean and which structure uses it?::First in, first out: a queue.
What does `peek` do?::Returns the top item of a stack without removing it.
What is the advantage of a circular queue over a linear queue?::The space freed at the front of the array can be used again.
What does a null pointer mean in a linked list?::That there are no more nodes.
Name two ways of dealing with collisions.::Open addressing (linear probing) and chaining.
What is the value of `5 3 4 + *` in reverse Polish?::35, because $5 \times (3 + 4) = 35$.
What is the difference between a record and an array?::A record's fields may have different types; an array's items all have the same type.
What does rehashing involve?::Making a larger table and inserting every item again with a new hash function.
What does a dot product of 0 show about two non-zero vectors?::They are perpendicular.
What is the main drawback of a linked list?::There is no direct access: you must follow the pointers from the start.

## Explain why
#flashcards/oc/ch12/why
Why is a stack used for an undo feature?::The most recent action must be undone first, and a stack is last in, first out.
Why is inserting into a linked list quicker than inserting into the middle of an array?::Only pointers are changed, while in an array the items after that point must all be moved along.
Why must all the items be inserted again when a hash table is made larger?::The position depends on the table size through the hash function, so items would not be found at their old positions.
Why does an array give direct access to any item?::The items are the same size and next to each other, so the address can be calculated from the index.
Why is a circular queue better than shuffling items along in a linear queue?::Only a pointer changes at each dequeue, so nothing has to be moved and no space is wasted.

## True or false
#flashcards/oc/ch12/truefalse
True or false: A stack can be implemented using an array.::True. An array and a pointer to the top are enough.
True or false: In a linked list, neighbouring items must be next to each other in memory.::False. The pointers link them wherever they are stored.
True or false: Items leave a queue in the reverse of the order in which they arrived.::False. They leave in the same order; reversing is what a stack does.
True or false: In a priority queue, a high-priority item can leave before one that arrived earlier.::True. Order of arrival matters only for equal priorities.
True or false: A hash table with a good hash function never has collisions.::False. There are usually more possible keys than positions, so collisions can always occur.
True or false: A tuple can be changed after it is created.::False. Tuples are immutable.
True or false: A record can hold a string and an integer together.::True. Fields of a record can have different types.

## Quick questions
#flashcards/oc/ch12/mcq
5, 8 and 2 are pushed onto an empty stack in that order. Then there are two pops. What is left?::5 (2 comes off first and then 8, which leaves the first item pushed.)
A circular queue has 6 positions and the rear pointer is at 5. Where is the next item placed, if there is room?::0 ($(5 + 1) \bmod 6 = 0$.)
Which structure is the best choice for looking up a price by product code?::Hash table (The position is calculated from the key, so no search is needed on average.)
What is the value of the reverse Polish expression `8 3 2 * -`?::2 ($3 \times 2 = 6$ first, then $8 - 6 = 2$.)
An array of 8-byte values starts at address 400. What is the address of index 5?::440 ($400 + 5 \times 8 = 440$.)
What is the dot product of $[2, -1, 3]$ and $[4, 5, 1]$?::6 ($8 - 5 + 3 = 6$.)
Which statement about a dynamic data structure is true?::Its size can change while the program runs (It takes memory as it needs it, though the total is still limited.)
With the hash function key MOD 10, which pair of keys collides?::27 and 57 (Both 27 and 57 leave remainder 7.)

## Cause and effect
#flashcards/oc/ch12/cause
What does this lead to: An item is popped from an empty stack?::A stack underflow error occurs.
What does this lead to: Items leave a linear queue in an array?::The space at the front cannot be used again.
What does this lead to: The load factor of a hash table gets close to 1?::Collisions become frequent and searches slow down.
What does this lead to: A linked list node's pointer is overwritten before it is copied?::The rest of the list is lost.
What does this lead to: A new item is inserted at the start of an array?::Every existing item has to move along by one place.
What does this lead to: Two keys give the same hash value?::A collision happens and the second item must be placed elsewhere.

## Common mistakes
#flashcards/oc/ch12/mistakes
What is wrong with: "A stack is first in, first out."::A stack is last in, first out. A queue is first in, first out.
What is wrong with: "`pop` returns the top item and leaves it on the stack."::That is `peek`. `pop` removes the item.
What is wrong with: "A linked list can be indexed directly, like an array."::You must follow the pointers from the start to reach an item.
What is wrong with: "In `9 4 -` the result is 4 - 9."::The first value pushed is the left operand, so it is $9 - 4 = 5$.
What is wrong with: "The dot product of two vectors is a vector."::It is a single number, called a scalar.

## Sequences
#flashcards/oc/ch12/order
Put in order: Pushing an item onto a stack::Check whether the stack is full → If it is full, report an overflow error → Otherwise increase the top pointer by 1 → Store the item at the position of the top pointer
Put in order: Searching a hash table that uses linear probing::Apply the hash function to the key → Go to that position → If the key is there, return its value → If a different key is there, move to the next position, wrapping round at the end → If an empty position is reached, report that the key is not in the table

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
