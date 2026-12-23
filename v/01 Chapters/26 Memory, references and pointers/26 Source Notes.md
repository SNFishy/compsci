---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 26
page: "source"
tags: ["oc/ch26", "oc/source"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 26"]]})
```

> [!tabs]
> **Source** [[26 Simple Notes|Simple]] [[26 Derivations|Proofs]] [[26 Flashcards|Flashcards]] [[26 Practice Questions|Questions]] [[26 Exam Paper|Paper]] [[26 Definitions|Defs]] [[26 Equations|Eqns]] [[25 Source Notes|◀ 25]] [[27 Source Notes|27 ▶]]

# 26 · Memory, references and pointers

> [!lede]
> The full notes for chapter 26, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 26 · Source Notes
> Written for this site from read alongside *Dive Into Systems* (Matthews, Newhall, Webb), with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 26, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 26})
```

## Contents
[[#26.1 Memory as one long list|26.1]] · [[#26.2 Names, objects and references|26.2]] · [[#26.3 Aliasing, copying and function calls|26.3]] · [[#26.4 The stack and the heap|26.4]] · [[#26.5 Arrays, strides and locality|26.5]] · [[#26.6 Records, padding and byte order|26.6]]

## 26.1 Memory as one long list

> [!sec]- Read 26.1
> Main memory is a sequence of bytes. Each byte has a **memory address**, which is just its position: 0, 1, 2 and so on. A processor reads or writes a few bytes at a time, starting from an address. We can model this in Python with a `bytearray`, where the index plays the part of the address.
>
> A value larger than one byte fills several neighbouring bytes, and its address is that of the first one. A **pointer** is a value that is itself an address. Following a pointer to the data it refers to is called **dereferencing**. There is nothing special about the bits: the same 4 bytes could be an integer, four characters or a pointer, and it is the program that decides how to use them.
>
> ```python
> ram = bytearray(32)                      # 32 bytes of memory, all zero
>
> def store(addr, value): ram[addr:addr + 4] = value.to_bytes(4, "little")
> def load(addr): return int.from_bytes(ram[addr:addr + 4], "little")
>
> store(8, 1234)       # an integer at address 8
> store(20, 8)         # a pointer at address 20: it holds the address 8
> p = load(20)         # read the pointer
> print(p, load(p))    # follow it
> # 8 1234
> store(p, 99)         # write through the pointer
> print(load(8))
> # 99
> ```
>
> A **null pointer** is a reserved value (usually 0) that means "points at nothing". Following it is an error. In languages with raw pointers, such as C, a program can also calculate with addresses and go outside an object by mistake. Python hides addresses and checks every index, so the same mistake raises an `IndexError` instead of silently damaging other data.
>
> A machine with $n$-bit addresses can name $2^n$ bytes. That is why 32-bit systems are limited to 4 GiB of address space per process.


## 26.2 Names, objects and references

> [!sec]- Read 26.2
> In Python, a variable does not contain a value. Each value is an **object** somewhere in memory, and a variable name is bound to a **reference** to that object. A reference is a pointer that the language manages for you: you can copy it and follow it, but you cannot do arithmetic with it.
>
> Assignment copies the reference and never the object. After `b = a`, both names refer to the same object. The operator `is` asks whether two references are the same, while `==` asks whether two objects have equal contents. The function `id(x)` returns an integer that is unique to the object during its lifetime. In CPython, the usual version of Python, this number is the address of the object.
>
> ```python
> a = [1, 2]
> b = a              # copies the reference
> c = [1, 2]         # makes a new object
> print(a is b, a is c, a == c)     # True False True
> print(id(a) == id(b))             # True
> b.append(3)
> print(a, c)                       # [1, 2, 3] [1, 2]
> b = [0]            # rebinds b only
> print(a)                          # [1, 2, 3]
> ```
>
> The last two lines show the key difference. `b.append(3)` follows the reference and **mutates** the object, so the change is visible through `a` too. `b = [0]` changes the name `b` to refer to a different object and leaves the old one alone. The first is mutation and the second is **rebinding**.
>
> Use `is` only for identity tests such as `x is None`. CPython reuses some small integers and strings to save memory, so `is` may appear to work for comparing values in a small test and then fail on other data.


## 26.3 Aliasing, copying and function calls

> [!sec]- Read 26.3
> **Aliasing** means that two or more references lead to the same object. It is useful, because sharing is cheap, but it also causes bugs when code changes an object that something else relies on.
>
> A **shallow copy** makes a new outer object but copies only the references inside it. A **deep copy** also copies every object that can be reached. For a list of numbers a shallow copy is enough, because numbers are immutable. For a list of lists it is not.
>
> ```python
> import copy
> grid = [[0, 0], [0, 0]]
> s, d = grid[:], copy.deepcopy(grid)
> grid[0][0] = 9
> print(s, d)                 # [[9, 0], [0, 0]] [[0, 0], [0, 0]]
> wrong = [[0] * 2] * 3       # three references to one row
> wrong[0][0] = 7
> print(wrong)                # [[7, 0], [7, 0], [7, 0]]
> ```
>
> When a function is called, each parameter becomes a new name for the argument's object. This rule is often called **call by sharing**. The function can mutate an object that the caller passed in, but rebinding the parameter does not affect the caller's variable.
>
> > [!example] Mutation or rebinding?
> > `def f(xs): xs.append(1)` and `def g(xs): xs = xs + [1]` are both called with `data = [5]`.
> > In `f`, the name `xs` refers to the caller's list, and `append` mutates it, so `data` becomes `[5, 1]`.
> > In `g`, `xs + [1]` builds a new list and `xs` is rebound to it, so `data` stays `[5]`.
> > Writing `xs += [1]` in `g` would mutate the caller's list, because `+=` on a list works in place.
>
> A mutable default argument, such as `def h(x, seen=[])`, is a common trap. The list is created once, when the function is defined, and is then shared by every call that uses the default.


## 26.4 The stack and the heap

> [!sec]- Read 26.4
> A running program uses memory in two main ways.
>
> The **call stack** holds one **stack frame** for each function call that has not finished. A frame contains the call's local variables, its parameters and the place to return to. Calls finish in last-in, first-out order, so allocating a frame only means moving the **stack pointer** down, and freeing it means moving the pointer back. This is very fast, but data in a frame disappears when the function returns.
>
> The **heap** is the region for data whose lifetime does not match a single call. (It has nothing to do with the heap data structure.) An allocator must find a free block of the right size, and somebody must decide when the block can be used again.
>
> In C the programmer does this by hand. Forgetting to free a block is a **memory leak**. Using a block after freeing it is a **use-after-free** bug, which may corrupt data or give an attacker a way in. In CPython all objects live on the heap, and the stack frames hold references to them. Each object keeps a **reference count**. When the count reaches zero, the object is freed at once. Objects that refer to each other in a cycle never reach zero, so a separate **garbage collector** looks for unreachable cycles from time to time.
>
> > [!example] What survives a return?
> > `def make(): a = [1, 2]; return a` is called by `x = make()`.
> > During the call, the frame of `make` holds the reference `a`, and the list is on the heap with one reference to it.
> > At the return, the reference is handed back and stored in `x`. The frame and the name `a` are gone.
> > The list still has a reference, so it survives. If the caller ignored the result, the count would drop to 0 and the list would be freed.
>
> Very deep recursion uses up the stack. Python stops this early with a `RecursionError`, with a default limit of about 1000 frames.


## 26.5 Arrays, strides and locality

> [!sec]- Read 26.5
> An **array** stores items of equal size next to each other. If the first item is at address $B$ and each item takes $s$ bytes, item $i$ is at $B + i\,s$. This calculation takes the same time for any $i$, which is why indexing is $O(1)$.
>
> A 2D array must also be flattened into this one line of memory. In **row-major order**, whole rows follow each other, so with $C$ columns item $(i,j)$ is at $B + (i\,C + j)\,s$. The **stride** of an index is the number of bytes to jump when that index increases by 1. Here the row stride is $C\,s$ and the column stride is $s$. In column-major order the roles are swapped.
>
> ```python
> def address(base, i, j, cols, size):
>     return base + (i * cols + j) * size
>
> print(address(1000, 0, 0, 5, 8), address(1000, 0, 1, 5, 8), address(1000, 1, 0, 5, 8))
> # 1000 1008 1040
> print(address(1000, 2, 3, 5, 8))
> # 1104
> ```
>
> Strides affect speed. The processor's cache fetches a block of neighbouring bytes at a time, often 64. Visiting a row-major array row by row uses all of each block. Visiting it column by column with a large stride may use only one item of each block and can be several times slower, although both loops do the same number of steps.
>
> A Python list is an array of references, not of values. Its items can have any type, because every slot is one pointer (8 bytes on a 64-bit system), but reading an item means following a pointer to another part of memory. The `array` module and NumPy store the raw values side by side, which is smaller and faster for numbers.


## 26.6 Records, padding and byte order

> [!sec]- Read 26.6
> A record (called a struct in C) stores its fields one after another. Many processors read a value faster, or only at all, when its address is a multiple of its size. This is **alignment**. To achieve it, a compiler leaves unused **padding** bytes between fields, and also at the end so that the next record in an array is aligned.
>
> Python's `ctypes` module lays out records like the C compiler of the same machine, so we can look at the sizes.
>
> ```python
> import ctypes, struct
>
> class Bad(ctypes.Structure):
>     _fields_ = [("a", ctypes.c_int8), ("b", ctypes.c_int32), ("c", ctypes.c_int8)]
> class Good(ctypes.Structure):
>     _fields_ = [("b", ctypes.c_int32), ("a", ctypes.c_int8), ("c", ctypes.c_int8)]
>
> print(ctypes.sizeof(Bad), Bad.b.offset, ctypes.sizeof(Good))   # 12 4 8
> print(struct.pack("<I", 0x12345678).hex(" "))                  # 78 56 34 12
> print(struct.pack(">I", 0x12345678).hex(" "))                  # 12 34 56 78
> ```
>
> Both records hold 6 bytes of data. In `Bad`, field `b` must start at a multiple of 4, so 3 bytes are wasted after `a` and 3 more after `c`. Putting the largest fields first saves 4 bytes per record.
>
> **Endianness** is the order of the bytes within a value. A **little-endian** machine puts the least significant byte at the lowest address, and a **big-endian** machine puts the most significant byte there. x86 is little-endian and ARM is nearly always used that way, while network protocols use big-endian order. Endianness changes the order of whole bytes, not the bits inside each byte, and it matters only when bytes are shared between machines or viewed one at a time. A program that saves binary data should state the order explicitly, as the `<` and `>` signs do above.

## Key Terms

[[26 Definitions#Address|address]], [[26 Definitions#Pointer|pointer]], [[26 Definitions#Dereferencing|dereferencing]], [[26 Definitions#Reference|reference]], [[26 Definitions#Aliasing|aliasing]], [[26 Definitions#Shallow copy|shallow copy]], [[26 Definitions#Deep copy|deep copy]], [[26 Definitions#Stack frame|stack frame]], [[26 Definitions#Heap (memory)|heap (memory)]], [[26 Definitions#Memory leak|memory leak]], [[26 Definitions#Stride|stride]], [[26 Definitions#Row-major order|row-major order]], [[26 Definitions#Padding|padding]], [[26 Definitions#Endianness|endianness]]

## Summary

Memory is one long numbered list of bytes, and a pointer or reference is simply a number that says where something is.

---
Worked problems are in [[26 Practice Questions]] and the chapter paper is [[26 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 26})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 26, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
