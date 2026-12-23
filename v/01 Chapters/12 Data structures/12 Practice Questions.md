---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 12
page: "questions"
tags: ["oc/ch12", "oc/questions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 12"]]})
```

> [!tabs]
> [[12 Source Notes|Source]] [[12 Simple Notes|Simple]] [[12 Derivations|Proofs]] [[12 Flashcards|Flashcards]] **Questions** [[12 Exam Paper|Paper]] [[12 Definitions|Defs]] [[12 Equations|Eqns]] [[11 Practice Questions|◀ 11]] [[13 Practice Questions|13 ▶]]

# 12 · Practice Questions

> [!lede]
> 30 questions for chapter 12

> [!about]- How this page works
> 16 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 12})
```

> [!list]- Show all 30 questions as one long list (for searching or printing)
> ### Question 12-1
> Compare a stack and a queue. [3]
>
> > [!mine]- Mark scheme
> > - A stack is last in, first out ✓
> > - A queue is first in, first out ✓
> > - A stack uses one pointer at the top, while a queue uses front and rear pointers ✓
>
>
> ### Question 12-2
> Describe how an item is removed from a circular queue held in an array. [4]
>
> > [!mine]- Mark scheme
> > - Check that the queue is not empty ✓
> > - Read the item at the front pointer ✓
> > - Increase the front pointer by 1, using MOD so that it wraps round ✓
> > - Reduce the count of items by 1 ✓
>
>
> ### Question 12-3
> Explain what a collision is and describe two ways of dealing with it. [3]
>
> > [!mine]- Mark scheme
> > - A collision is when two keys hash to the same position ✓
> > - Open addressing puts the item in the next free position ✓
> > - Chaining keeps a list of the items at each position ✓
>
>
> ### Question 12-4
> State two advantages and two disadvantages of a linked list compared with an array. [4]
>
> > [!mine]- Mark scheme
> > - It can grow and shrink as needed ✓
> > - Inserting and deleting change only pointers ✓
> > - There is no direct access by index ✓
> > - Extra memory is needed for the pointers ✓
>
>
> ### Question 12-5
> Why is a stack used for an undo feature? [2]
>
> > [!mine]- Model answer
> > The most recent action must be undone first, and a stack is last in, first out.
>
>
> ### Question 12-6
> Why is inserting into a linked list quicker than inserting into the middle of an array? [2]
>
> > [!mine]- Model answer
> > Only pointers are changed, while in an array the items after that point must all be moved along.
>
>
> ### Question 12-7
> Why must all the items be inserted again when a hash table is made larger? [2]
>
> > [!mine]- Model answer
> > The position depends on the table size through the hash function, so items would not be found at their old positions.
>
>
> ### Question 12-8
> Why does an array give direct access to any item? [2]
>
> > [!mine]- Model answer
> > The items are the same size and next to each other, so the address can be calculated from the index.
>
>
> ### Question 12-9
> Why is a circular queue better than shuffling items along in a linear queue? [2]
>
> > [!mine]- Model answer
> > Only a pointer changes at each dequeue, so nothing has to be moved and no space is wasted.
>
>
> ### Question 12-10
> True or false? A stack can be implemented using an array. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** An array and a pointer to the top are enough.
>
>
> ### Question 12-11
> True or false? In a linked list, neighbouring items must be next to each other in memory. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** The pointers link them wherever they are stored.
>
>
> ### Question 12-12
> True or false? Items leave a queue in the reverse of the order in which they arrived. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** They leave in the same order; reversing is what a stack does.
>
>
> ### Question 12-13
> True or false? In a priority queue, a high-priority item can leave before one that arrived earlier. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Order of arrival matters only for equal priorities.
>
>
> ### Question 12-14
> True or false? A hash table with a good hash function never has collisions. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** There are usually more possible keys than positions, so collisions can always occur.
>
>
> ### Question 12-15
> True or false? A tuple can be changed after it is created. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Tuples are immutable.
>
>
> ### Question 12-16
> True or false? A record can hold a string and an integer together. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Fields of a record can have different types.
>
>
> ### Question 12-17
> These operations are carried out on an empty stack: `push(43), push(37), push(36), pop(), pop(), push(44), pop(), push(47)`. List the items left, from the bottom to the top, separated by commas. [2]
>
> > [!mine]- Worked answer
> > Each pop removes the item pushed most recently.
> > The items popped are 36, 37, 44.
> > The stack holds 43, 47.
> > **Answer: $\texttt{43,\ 47}$**
>
>
> ### Question 12-18
> A circular queue is held in an array with positions 0 to 5. The front item is at position 4 and the queue holds 4 items. Then 2 items are enqueued and 2 items are dequeued. Give the position of the front item and the position of the rear item afterwards, in that order, separated by a comma. [3]
>
> > [!mine]- Worked answer
> > The rear item starts at $(4 + 4 - 1) \bmod 6 = 1$.
> > After enqueuing 2, the rear is at $(1 + 2) \bmod 6 = 3$.
> > After dequeuing 2, the front is at $(4 + 2) \bmod 6 = 0$.
> > The answer is 0, 3.
> > **Answer: $\texttt{0,\ 3}$**
>
>
> ### Question 12-19
> Convert `3 * (1 * 5 - 4)` to reverse Polish notation. Operators of equal priority are done from left to right. Keep the numbers in the same order and put spaces between the symbols. [2]
>
> > [!mine]- Worked answer
> > Write each operator after both of its operands, starting with the operation that is done first.
> > In reverse Polish it is `3 1 5 * 4 - *`.
> > The answer is 3 1 5 * 4 - *.
> > **Answer: $\texttt{3\ 1\ 5\ *\ 4\ -\ *}$**
>
>
> ### Question 12-20
> A linked list is held in this table, with the start pointer equal to 0.
>
> | Index | Data | Next |
> |---|---|---|
> | 0 | Yak | 1 |
> | 1 | Pig | 4 |
> | 2 | Hen | 3 |
> | 3 | Owl | null |
> | 4 | Cat | 2 |
>
> A new item is placed at index 5 and must come straight after Pig. Give the new Next value of index 5 and then the new Next value of index 1, separated by a comma. [3]
>
> > [!mine]- Worked answer
> > Pig is at index 1 and points to 4.
> > The new node takes over that pointer, so its Next is 4.
> > Then index 1 points to the new node at 5.
> > The answer is 4, 5.
> > **Answer: $\texttt{4,\ 5}$**
>
>
> ### Question 12-21
> A hash table has positions 0 to 9. The hash function is key MOD 10, and collisions use linear probing (try the next position, going back to 0 after 9). The keys 79, 27, 96, 66, 81 are inserted in that order into an empty table. List the position of each key, in the same order, separated by commas. [4]
>
> > [!mine]- Worked answer
> > $79 \bmod 10 = 9$, so 79 goes in 9.
> > $27 \bmod 10 = 7$, so 27 goes in 7.
> > $96 \bmod 10 = 6$, so 96 goes in 6.
> > $66 \bmod 10 = 6$, which is taken, so 66 moves along to 8.
> > $81 \bmod 10 = 1$, so 81 goes in 1.
> > The positions are 9, 7, 6, 8, 1.
> > **Answer: $\texttt{9,\ 7,\ 6,\ 8,\ 1}$**
>
>
> ### Question 12-22
> A 2D array has 10 rows and 13 columns, with items of 8 bytes each, stored row by row from address 3100. Rows and columns are numbered from 0. What is the address of the item in row 4, column 11? [3]
>
> > [!mine]- Worked answer
> > Items before it: $4 \times 13 + 11 = 63$.
> > $3100 + 63 \times 8 = 3604$.
> > **Answer: $3{,}604$**
>
>
> ### Question 12-23
> Find the dot product of $u = [8, 5, -2]$ and $v = [2, -4, -5]$. [2]
>
> > [!mine]- Worked answer
> > Multiply matching components: $8 \times 2 = 16$, $5 \times (-4) = -20$, $-2 \times (-5) = 10$.
> > Add them: 6.
> > **Answer: $6$**
>
>
> ### Question 12-24
> These operations are carried out on an empty stack: `push(45), push(49), push(28), pop(), pop(), push(31), pop(), push(2)`. List the values popped, in order, separated by commas. [2]
>
> > [!mine]- Worked answer
> > Each pop removes the item pushed most recently.
> > The values popped are 28, 49, 31.
> > **Answer: $\texttt{28,\ 49,\ 31}$**
>
>
> ### Question 12-25
> A circular queue is held in an array with positions 0 to 5. The front item is at position 1 and the queue holds 1 item. Then 4 items are enqueued and 2 items are dequeued. Give the position of the front item and the position of the rear item afterwards, in that order, separated by a comma. [3]
>
> > [!mine]- Worked answer
> > The rear item starts at $(1 + 1 - 1) \bmod 6 = 1$.
> > After enqueuing 4, the rear is at $(1 + 4) \bmod 6 = 5$.
> > After dequeuing 2, the front is at $(1 + 2) \bmod 6 = 3$.
> > The answer is 3, 5.
> > **Answer: $\texttt{3,\ 5}$**
>
>
> ### Question 12-26
> Convert `(3 + 7) * 3` to reverse Polish notation. Operators of equal priority are done from left to right. Keep the numbers in the same order and put spaces between the symbols. [2]
>
> > [!mine]- Worked answer
> > Write each operator after both of its operands, starting with the operation that is done first.
> > In reverse Polish it is `3 7 + 3 *`.
> > The answer is 3 7 + 3 *.
> > **Answer: $\texttt{3\ 7\ +\ 3\ *}$**
>
>
> ### Question 12-27
> A linked list is held in this table, with the start pointer equal to 3.
>
> | Index | Data | Next |
> |---|---|---|
> | 0 | Owl | 4 |
> | 1 | Elk | 0 |
> | 2 | Rat | 1 |
> | 3 | Ant | 2 |
> | 4 | Yak | null |
>
> A new item is placed at index 5 and must come straight after Owl. Give the new Next value of index 5 and then the new Next value of index 0, separated by a comma. [3]
>
> > [!mine]- Worked answer
> > Owl is at index 0 and points to 4.
> > The new node takes over that pointer, so its Next is 4.
> > Then index 0 points to the new node at 5.
> > The answer is 4, 5.
> > **Answer: $\texttt{4,\ 5}$**
>
>
> ### Question 12-28
> A hash table has positions 0 to 6. The hash function is key MOD 7, and collisions use linear probing (try the next position, going back to 0 after 6). The keys 75, 14, 58, 72, 37 are inserted in that order into an empty table. List the position of each key, in the same order, separated by commas. [4]
>
> > [!mine]- Worked answer
> > $75 \bmod 7 = 5$, so 75 goes in 5.
> > $14 \bmod 7 = 0$, so 14 goes in 0.
> > $58 \bmod 7 = 2$, so 58 goes in 2.
> > $72 \bmod 7 = 2$, which is taken, so 72 moves along to 3.
> > $37 \bmod 7 = 2$, which is taken, so 37 moves along to 4.
> > The positions are 5, 0, 2, 3, 4.
> > **Answer: $\texttt{5,\ 0,\ 2,\ 3,\ 4}$**
>
>
> ### Question 12-29
> A 2D array has 9 rows and 11 columns, with items of 8 bytes each, stored row by row from address 2500. Rows and columns are numbered from 0. What is the address of the item in row 6, column 0? [3]
>
> > [!mine]- Worked answer
> > Items before it: $6 \times 11 + 0 = 66$.
> > $2500 + 66 \times 8 = 3028$.
> > **Answer: $3{,}028$**
>
>
> ### Question 12-30
> $u = [9, -5, 4]$ and $v = [4, 8, 7]$. Find $3u + v$. Give the components in order, separated by commas. [2]
>
> > [!mine]- Worked answer
> > $3u = [27, -15, 12]$.
> > $v = [4, 8, 7]$.
> > Add matching components: 31, -7, 19.
> > **Answer: $\texttt{31,\ -7,\ 19}$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
