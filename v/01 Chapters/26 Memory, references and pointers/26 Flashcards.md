---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 26
page: "flashcards"
tags: ["oc/ch26", "oc/flashcards"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 26"]]})
```

> [!tabs]
> [[26 Source Notes|Source]] [[26 Simple Notes|Simple]] [[26 Derivations|Proofs]] **Flashcards** [[26 Practice Questions|Questions]] [[26 Exam Paper|Paper]] [[26 Definitions|Defs]] [[26 Equations|Eqns]] [[25 Flashcards|◀ 25]] [[27 Flashcards|27 ▶]]

# 26 · Flashcards

> [!lede]
> 84 flashcards for chapter 26. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch26/definitions
Define: Address::The number that gives the position of a byte in memory.
Define: Pointer::A value that is the address of some other data.
Define: Dereferencing::Following a pointer or reference to reach the data it refers to.
Define: Reference::A pointer that the programming language manages, which can be copied and followed but not calculated with.
Define: Aliasing::The situation in which two or more references lead to the same object.
Define: Shallow copy::A new outer object whose contents are the same references as in the original.
Define: Deep copy::A new object in which everything that can be reached from the original has been copied too.
Define: Stack frame::The block of memory that holds the parameters, local variables and return address of one function call.
Define: Heap (memory)::The region of memory for data whose lifetime does not depend on a single function call.
Define: Memory leak::Memory that is no longer needed but has not been freed.
Define: Stride::The number of bytes between items that are neighbours along one index of an array.
Define: Row-major order::A layout of a 2D array in which the rows are stored one after another.
Define: Padding::Unused bytes added to a record so that its fields are aligned.
Define: Endianness::The order in which the bytes of a multi-byte value are stored in memory.

## Name the term
#flashcards/oc/ch26/terms
Which term means: The number that gives the position of a byte in memory.::Address
Which term means: A value that is the address of some other data.::Pointer
Which term means: Following a pointer or reference to reach the data it refers to.::Dereferencing
Which term means: A pointer that the programming language manages, which can be copied and followed but not calculated with.::Reference
Which term means: The situation in which two or more references lead to the same object.::Aliasing
Which term means: A new outer object whose contents are the same references as in the original.::Shallow copy
Which term means: A new object in which everything that can be reached from the original has been copied too.::Deep copy
Which term means: The block of memory that holds the parameters, local variables and return address of one function call.::Stack frame
Which term means: The region of memory for data whose lifetime does not depend on a single function call.::Heap (memory)
Which term means: Memory that is no longer needed but has not been freed.::Memory leak
Which term means: The number of bytes between items that are neighbours along one index of an array.::Stride
Which term means: A layout of a 2D array in which the rows are stored one after another.::Row-major order
Which term means: Unused bytes added to a record so that its fields are aligned.::Padding
Which term means: The order in which the bytes of a multi-byte value are stored in memory.::Endianness

## Equations
#flashcards/oc/ch26/equations
State the formula for: Address of an array item::$A(i) = B + i\,s$
In $A(i) = B + i\,s$, what does each symbol mean?::$A(i)$ = address of item $i$, $B$ = address of the first item, $s$ = size of one item in bytes
When do you use: Address of an array item?::Use for any array with items of equal size and indices that start at 0.
State the formula for: Address in a row-major 2D array::$A(i,j) = B + (i\,C + j)\,s$
In $A(i,j) = B + (i\,C + j)\,s$, what does each symbol mean?::$B$ = address of item $(0{,}0)$, $C$ = number of columns, $s$ = item size in bytes, $i$ = row index, $j$ = column index
When do you use: Address in a row-major 2D array?::Use when a table is stored row by row. For column-major order use $B + (j\,R + i)\,s$ with $R$ rows.
State the formula for: Size of an address space::$M = 2^{n}\ \text{bytes}$
In $M = 2^{n}\ \text{bytes}$, what does each symbol mean?::$M$ = number of bytes that can be addressed, $n$ = number of bits in an address
When do you use: Size of an address space?::Use when each address names one byte.
State the formula for: Aligned offset::$o' = \left\lceil \frac{o}{a} \right\rceil a$
In $o' = \left\lceil \frac{o}{a} \right\rceil a$, what does each symbol mean?::$o$ = first free offset, $a$ = alignment of the next field, $o'$ = offset where the field starts
When do you use: Aligned offset?::Use when working out padding. The total size is rounded up in the same way, using the largest alignment in the record.

## Key facts
#flashcards/oc/ch26/facts
What does `b = a` copy when `a` is a list?::Only the reference. Both names then refer to the same list.
What is the difference between `is` and `==`?::`is` tests whether two references lead to the same object, and `==` tests whether the objects have equal values.
What does `id(x)` give in CPython?::The address of the object, which is unique during the object's lifetime.
What is stored in a stack frame?::The parameters, local variables and return address of one function call.
When does CPython free an object?::When its reference count reaches zero, or when the garbage collector finds that it is part of an unreachable cycle.
What is a use-after-free bug?::Using memory through a pointer after the memory has been freed.
What is the row stride of a row-major array with C columns and s-byte items?::C times s bytes.
What does a Python list store in its slots?::References to objects, not the objects themselves.
In a little-endian machine, which byte is at the lowest address?::The least significant byte.
Which byte order do network protocols use?::Big-endian.
Why might a record with 6 bytes of fields take 12 bytes?::Padding is added so that each field, and each record in an array, is aligned.

## Explain why
#flashcards/oc/ch26/why
Why does changing a list inside a function sometimes change the caller's list?::The parameter is a new reference to the same object. Mutating that object is visible through every reference to it.
Why is array indexing O(1)?::The address is calculated directly as the base plus the index times the item size, whatever the index is.
Why can reference counting alone not free every unused object?::Objects in a cycle refer to each other, so their counts never reach zero even when the program cannot reach them.
Why is stack allocation faster than heap allocation?::The stack only moves its pointer, because calls end in last-in first-out order. The heap must search for a free block and keep records.
Why is looping over a row-major array column by column slow?::Each step jumps a whole row, so it uses only a little of each cache block that is fetched.

## True or false
#flashcards/oc/ch26/truefalse
True or false: A shallow copy of a list of integers behaves as an independent list.::True. Integers are immutable, so sharing them can never be noticed.
True or false: If `a == b` is true then `a is b` must be true.::False. Two different objects can have equal contents.
True or false: Local variables of a function normally stay in memory after it returns.::False. The stack frame is removed. Only objects that are still referred to survive.
True or false: On a little-endian machine the bits inside each byte are reversed.::False. Endianness changes the order of whole bytes only.
True or false: Reordering the fields of a record can change its size.::True. The amount of padding depends on the order of the fields.
True or false: Rebinding a parameter inside a function changes the caller's variable.::False. It only makes the local name refer to another object.
True or false: A Python list can hold items of different types because each slot is a reference.::True. All references have the same size, whatever they refer to.

## Quick questions
#flashcards/oc/ch26/mcq
What does this print? `a = [1]; b = a; b = b + [2]; print(a)`::[1] (`b + [2]` builds a new list and `b` is rebound to it, so `a` is not affected.)
What does this print? `a = [1]; b = a; b += [2]; print(a)`::[1, 2] (For lists, `+=` changes the object in place, and both names refer to that object.)
An array of 8-byte items starts at address 2000. What is the address of item 10?::2080 (2000 + 10 x 8 = 2080, because the indices start at 0.)
The 32-bit value 0x0A0B0C0D is stored at address 100 on a little-endian machine. Which byte is at address 100?::0x0D (Little-endian puts the least significant byte first. The hex digits inside a byte are not swapped.)
What happens to a CPython object when its reference count reaches zero?::It is freed at once (Reference counting frees an object as soon as nothing refers to it.)
Which statement makes three separate rows?::[[0] * 3 for _ in range(3)] (The comprehension evaluates `[0] * 3` afresh for each row. The others repeat one reference.)
How much memory can a 16-bit address name, one byte per address?::64 KiB (2 to the power 16 is 65536 bytes, which is 64 KiB.)
Where is the list created by a Python function stored while the function runs?::On the heap, with a reference to it in the stack frame (CPython keeps every object on the heap, and frames hold only references.)

## Cause and effect
#flashcards/oc/ch26/cause
What does this lead to: Two names refer to one list and it is changed through one of them?::The change is seen through the other name
What does this lead to: A function returns?::Its stack frame is removed
What does this lead to: The last reference to an object disappears?::CPython frees the object
What does this lead to: A block is freed but a pointer to it is still used?::The program may read or damage unrelated data
What does this lead to: Recursion never reaches its base case?::The stack fills up and Python raises RecursionError
What does this lead to: A binary file is written little-endian and read as big-endian?::The numbers come out wrong because their bytes are in reverse order

## Common mistakes
#flashcards/oc/ch26/mistakes
What is wrong with: "`b = a` makes a copy of the list `a`."::It copies only the reference. Use `a[:]`, `list(a)` or `copy.deepcopy(a)` for a copy.
What is wrong with: "`[[0] * 3] * 3` makes three independent rows."::It makes three references to one row, so changing one changes all of them.
What is wrong with: "The heap in memory management is a binary heap."::It is only a pool of memory for allocation. The shared name is a coincidence.
What is wrong with: "Item 5 of an array of 4-byte items at address 100 is at address 105."::The index must be multiplied by the item size, so it is at 100 + 5 x 4 = 120.
What is wrong with: "The size of a record is always the sum of its field sizes."::Padding for alignment can make it larger.

## Sequences
#flashcards/oc/ch26/order
Put in order: Calling a function and returning::The caller evaluates the arguments → A new stack frame is created for the call → The parameters are bound to the arguments in the new frame → The body of the function runs and uses its local variables → The return value is handed back to the caller → The frame is removed and the caller continues
Put in order: Following a pointer in the RAM model::Load the bytes at the address of the pointer variable → Interpret those bytes as an address → Go to that address in memory → Load the bytes stored there → Interpret them as the required type of data

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
