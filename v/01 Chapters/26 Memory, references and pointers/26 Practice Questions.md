---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 26
page: "questions"
tags: ["oc/ch26", "oc/questions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 26"]]})
```

> [!tabs]
> [[26 Source Notes|Source]] [[26 Simple Notes|Simple]] [[26 Derivations|Proofs]] [[26 Flashcards|Flashcards]] **Questions** [[26 Exam Paper|Paper]] [[26 Definitions|Defs]] [[26 Equations|Eqns]] [[25 Practice Questions|◀ 25]] [[27 Practice Questions|27 ▶]]

# 26 · Practice Questions

> [!lede]
> 30 questions for chapter 26

> [!about]- How this page works
> 16 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 26})
```

> [!list]- Show all 30 questions as one long list (for searching or printing)
> ### Question 26-1
> Explain the difference between a shallow copy and a deep copy of a list of lists. [3]
>
> > [!mine]- Mark scheme
> > - A shallow copy creates a new outer list ✓
> > - It contains references to the same inner lists, so changes to an inner list are seen in both ✓
> > - A deep copy also copies the inner lists, so the two structures are independent ✓
>
>
> ### Question 26-2
> Compare the stack and the heap as places to store data. [4]
>
> > [!mine]- Mark scheme
> > - The stack holds a frame for each active call and the heap holds data with other lifetimes ✓
> > - Stack memory is freed automatically when a function returns ✓
> > - Heap memory must be freed by the programmer or by a garbage collector ✓
> > - Stack allocation is faster because only a pointer moves ✓
>
>
> ### Question 26-3
> State what is meant by little-endian and give the bytes of 0x1234 in the order they are stored on a little-endian machine. [2]
>
> > [!mine]- Mark scheme
> > - The least significant byte is stored at the lowest address ✓
> > - The bytes are 34 then 12 ✓
>
>
> ### Question 26-4
> A record has a 1-byte field followed by an 8-byte field, each aligned to its own size. Describe how it is laid out and give its total size. [3]
>
> > [!mine]- Mark scheme
> > - The 1-byte field is at offset 0 ✓
> > - There are 7 bytes of padding so that the 8-byte field starts at offset 8 ✓
> > - The total size is 16 bytes ✓
>
>
> ### Question 26-5
> Why does changing a list inside a function sometimes change the caller's list? [2]
>
> > [!mine]- Model answer
> > The parameter is a new reference to the same object. Mutating that object is visible through every reference to it.
>
>
> ### Question 26-6
> Why is array indexing O(1)? [2]
>
> > [!mine]- Model answer
> > The address is calculated directly as the base plus the index times the item size, whatever the index is.
>
>
> ### Question 26-7
> Why can reference counting alone not free every unused object? [2]
>
> > [!mine]- Model answer
> > Objects in a cycle refer to each other, so their counts never reach zero even when the program cannot reach them.
>
>
> ### Question 26-8
> Why is stack allocation faster than heap allocation? [2]
>
> > [!mine]- Model answer
> > The stack only moves its pointer, because calls end in last-in first-out order. The heap must search for a free block and keep records.
>
>
> ### Question 26-9
> Why is looping over a row-major array column by column slow? [2]
>
> > [!mine]- Model answer
> > Each step jumps a whole row, so it uses only a little of each cache block that is fetched.
>
>
> ### Question 26-10
> True or false? A shallow copy of a list of integers behaves as an independent list. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Integers are immutable, so sharing them can never be noticed.
>
>
> ### Question 26-11
> True or false? If `a == b` is true then `a is b` must be true. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Two different objects can have equal contents.
>
>
> ### Question 26-12
> True or false? Local variables of a function normally stay in memory after it returns. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** The stack frame is removed. Only objects that are still referred to survive.
>
>
> ### Question 26-13
> True or false? On a little-endian machine the bits inside each byte are reversed. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Endianness changes the order of whole bytes only.
>
>
> ### Question 26-14
> True or false? Reordering the fields of a record can change its size. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** The amount of padding depends on the order of the fields.
>
>
> ### Question 26-15
> True or false? Rebinding a parameter inside a function changes the caller's variable. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It only makes the local name refer to another object.
>
>
> ### Question 26-16
> True or false? A Python list can hold items of different types because each slot is a reference. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** All references have the same size, whatever they refer to.
>
>
> ### Question 26-17
>
> ```python
> g = [[6] * 2] * 2
> g[0][1] = 2
> g[1][0] = 13
> print(g)
> ```
> What does this program print? [3]
>
> > [!mine]- Worked answer
> > Work out which names refer to the same object: plain assignment copies only the reference.
> > A method call or an item assignment changes the object, and every reference to it sees the change.
> > The output is [⁠[13, 2], [13, 2]]
> > **Answer: $\texttt{[{}[13,\ 2],\ [13,\ 2]]}$**
>
>
> ### Question 26-18
>
> ```python
> def f(p):
>     p[0] = 6
>     p = p + [13]
>
> x = [17, 15]
> f(x)
> print(x)
> ```
> What does this program print? [3]
>
> > [!mine]- Worked answer
> > At the start of the call p refers to the same list as x.
> > The item assignment changes the caller's list, but p + [...] is a new list.
> > The output is [6, 15]
> > **Answer: $\texttt{[6,\ 15]}$**
>
>
> ### Question 26-19
> An array of 2-byte items starts at address 2224. Which index has the item at address 2332? (Indices start at 0.) [2]
>
> > [!mine]- Worked answer
> > The offset is 2332 - 2224 = 108 bytes.
> > 108 / 2 = 54.
> > **Answer: $54$**
>
>
> ### Question 26-20
> A 2D array with 7 rows and 8 columns of 8-byte items is stored in column-major order from address 5864. What is the address of the item in row 3, column 3? (Indices start at 0.) [3]
>
> > [!mine]- Worked answer
> > Items before it: 3 x 7 + 3 = 24.
> > That is 24 x 8 = 192 bytes.
> > 5864 + 192 = 6056.
> > **Answer: $6{,}056$**
>
>
> ### Question 26-21
> A record has fields of 8, 2, 8, 4 bytes in this order. Each field starts at a multiple of its own size, and the total size is rounded up to a multiple of the largest field. How many bytes of padding does the record contain? [4]
>
> > [!mine]- Worked answer
> > The 8-byte field starts at offset 0.
> > The 2-byte field starts at offset 8.
> > The 8-byte field starts at offset 16 after 6 bytes of padding.
> > The 4-byte field starts at offset 24.
> > The fields end at 28. Rounding up to a multiple of 8 gives 32 bytes.
> > The fields use 22 bytes, so the padding is 32 - 22 = 10 bytes.
> > **Answer: $10$**
>
>
> ### Question 26-22
> Four bytes in memory, from the lowest address up, are CB 88 28 74. What 32-bit value do they form on a little-endian machine? Give 8 hex digits. [2]
>
> > [!mine]- Worked answer
> > On this machine the first byte is the least significant.
> > Written with the most significant byte first, the value is 742888CB.
> > **Answer: $\texttt{742888CB}$**
>
>
> ### Question 26-23
> Part of a memory is shown as address: contents. 16: 20, 20: 48, 40: 591, 48: 60, 60: 40. A program starts with the pointer 16 and loads a value from that address. It uses each loaded value as the next address. What value is loaded by load number 3? [2]
>
> > [!mine]- Worked answer
> > Address 16 holds 20.
> > Address 20 holds 48.
> > Address 48 holds 60.
> > Load number 3 gives 60.
> > **Answer: $60$**
>
>
> ### Question 26-24
>
> ```python
> x = [13, 9]
> y = x[:]
> y.append(15)
> x[0] = 6
> print(x, y)
> ```
> What does this program print? [3]
>
> > [!mine]- Worked answer
> > Work out which names refer to the same object: plain assignment copies only the reference.
> > A method call or an item assignment changes the object, and every reference to it sees the change.
> > The output is [6, 9] [13, 9, 15]
> > **Answer: $\texttt{[6,\ 9]\ [13,\ 9,\ 15]}$**
>
>
> ### Question 26-25
>
> ```python
> def f(p):
>     q = p
>     q.insert(0, 14)
>     p.append(17)
>
> x = [10, 15]
> f(x)
> print(x)
> ```
> What does this program print? [3]
>
> > [!mine]- Worked answer
> > At the start of the call p refers to the same list as x.
> > q and p both refer to the caller's list.
> > The output is [14, 10, 15, 17]
> > **Answer: $\texttt{[14,\ 10,\ 15,\ 17]}$**
>
>
> ### Question 26-26
> An array of 2-byte items starts at address 3088. What is the address of the item with index 41? (Indices start at 0.) [2]
>
> > [!mine]- Worked answer
> > The item is 41 x 2 = 82 bytes after the start.
> > 3088 + 82 = 3170.
> > **Answer: $3{,}170$**
>
>
> ### Question 26-27
> A 2D array with 7 rows and 10 columns of 8-byte items is stored in column-major order from address 3264. What is the address of the item in row 5, column 8? (Indices start at 0.) [3]
>
> > [!mine]- Worked answer
> > Items before it: 8 x 7 + 5 = 61.
> > That is 61 x 8 = 488 bytes.
> > 3264 + 488 = 3752.
> > **Answer: $3{,}752$**
>
>
> ### Question 26-28
> A record has fields of 2, 1, 2, 8 bytes in this order. Each field starts at a multiple of its own size, and the total size is rounded up to a multiple of the largest field. What is the size of the record in bytes? [4]
>
> > [!mine]- Worked answer
> > The 2-byte field starts at offset 0.
> > The 1-byte field starts at offset 2.
> > The 2-byte field starts at offset 4 after 1 byte of padding.
> > The 8-byte field starts at offset 8 after 2 bytes of padding.
> > The fields end at 16. Rounding up to a multiple of 8 gives 16 bytes.
> > **Answer: $16$**
>
>
> ### Question 26-29
> The 32-bit value 0xC38C5A7F is stored from address 0xBE0 on a big-endian machine. Which byte (two hex digits) is at address 0xBE3? [2]
>
> > [!mine]- Worked answer
> > The most significant byte is at the lowest address.
> > The bytes in order are C3 8C 5A 7F.
> > Address 0xBE3 holds 7F.
> > **Answer: $\texttt{7F}$**
>
>
> ### Question 26-30
> Part of a memory is shown as address: contents. 8: 16, 16: 52, 24: 44, 44: 8, 52: 627. A program starts with the pointer 24 and loads a value from that address. It uses each loaded value as the next address. What value is loaded by load number 4? [2]
>
> > [!mine]- Worked answer
> > Address 24 holds 44.
> > Address 44 holds 8.
> > Address 8 holds 16.
> > Address 16 holds 52.
> > Load number 4 gives 52.
> > **Answer: $52$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
