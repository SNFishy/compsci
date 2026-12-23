---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 2
page: "source"
tags: ["oc/ch02", "oc/source"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 2"]]})
```

> [!tabs]
> **Source** [[02 Simple Notes|Simple]] [[02 Derivations|Proofs]] [[02 Flashcards|Flashcards]] [[02 Practice Questions|Questions]] [[02 Exam Paper|Paper]] [[02 Definitions|Defs]] [[02 Equations|Eqns]] [[01 Source Notes|◀ 1]] [[03 Source Notes|3 ▶]]

# 2 · Functions, recursion and scope

> [!lede]
> The full notes for chapter 2, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 2 · Source Notes
> Written for this site from the AQA and OCR A-level Computer Science specifications; read alongside *Algorithmic Problem Solving with Python* (Schneider, Broschat, Dahmen) and Isaac Computer Science, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 2, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 2})
```

## Contents
[[#2.1 Procedures and functions|2.1]] · [[#2.2 Scope|2.2]] · [[#2.3 Passing by value and by reference|2.3]] · [[#2.4 The call stack|2.4]] · [[#2.5 Recursion|2.5]] · [[#2.6 Recursion or iteration?|2.6]] · [[#2.7 Functions as values|2.7]]

## 2.1 Procedures and functions

> [!sec]- Read 2.1
> A **subroutine** is a named block of code that carries out one task and can be called from anywhere in the program. A **function** is a subroutine that returns a value to the place where it was called. A **procedure** is a subroutine that carries out a task but does not return a value. Python uses `def` for both; a Python "procedure" really returns `None`.
>
> Subroutines bring clear benefits:
> - the code is written and tested once, then reused
> - a large problem is decomposed into parts that can be shared between programmers
> - the name documents what the code does
> - a fault can be found and corrected in one place
>
> A **parameter** is a variable in the subroutine's definition that receives a value when it is called. An **argument** is the actual value passed to the subroutine in a particular call. In the code below `width` and `height` are parameters, and `3` and `4` are arguments.
>
> ```python
> def area(width, height):
>     return width * height
>
> def show(label, value):
>     print(label + ":", value)
>
> show("Area", area(3, 4))   # Area: 12
> result = show("Test", 1)   # Test: 1
> print(result)              # None
> ```
>
> A `return` statement ends the function at once, so code after it on the same path never runs. Note the difference between printing and returning. A function that prints its answer cannot be used inside a larger expression, while a function that returns it can.


## 2.2 Scope

> [!sec]- Read 2.2
> The **scope** of a variable is the part of the program where that variable can be used. A **local variable** is declared inside a subroutine, exists only while that subroutine is running and cannot be seen from outside it. A **global variable** is declared in the main program and can be read from every subroutine.
>
> ```python
> count = 10
>
> def bump():
>     count = 1        # a new local variable
>     count = count + 1
>     return count
>
> def bump_global():
>     global count
>     count = count + 1
>
> print(bump(), count)   # 2 10
> bump_global()
> print(count)           # 11
> ```
>
> In `bump` the assignment creates a local `count` that hides the global one. This is called **shadowing**. In Python, `global` is needed before a subroutine can assign to a global variable.
>
> Good practice is to use local variables and pass data as parameters, for several reasons:
> - the subroutine is **self-contained**, so it can be reused in another program
> - two subroutines can use the same name without interfering
> - memory for local variables is freed when the subroutine ends
> - a bug is easier to trace, because only one subroutine can change the value
>
> Globals can still be justified for a value needed all over the program that rarely changes. The cost is that any subroutine might alter it, so a mistake in one place has a **side effect** somewhere else.


## 2.3 Passing by value and by reference

> [!sec]- Read 2.3
> **Passing by value** gives the subroutine a copy of the argument, so changes made inside do not affect the original. **Passing by reference** gives the subroutine the address of the argument, so changes made inside do affect the original. OCR asks for these terms directly and writes `byVal` and `byRef` in pseudocode; AQA expects you to use parameters and to know why local variables are preferred.
>
> | | By value | By reference |
> |---|---|---|
> | What is sent | a copy | an address |
> | Original changed? | no | yes |
> | Memory for large data | more, as it is copied | less |
> | Risk | none to the caller | unintended changes |
>
> > [!example] Tracing both kinds of parameter
> > `procedure double(x : byRef, y : byVal)` does `x = x * 2` and `y = y * 2`.
> > The main program has `a = 5` and `b = 5`, then calls `double(a, b)`.
> > `x` refers to `a` itself, so `a` becomes 10.
> > `y` is a copy of `b`, so `b` stays at 5.
>
> Python is slightly different from both. It passes a reference to an object. Reassigning the parameter has no effect outside, but changing a **mutable** object, such as a list, through the parameter can be seen by the caller. So `items.append(4)` inside a function changes the caller's list, while `items = [4]` does not.


## 2.4 The call stack

> [!sec]- Read 2.4
> When a subroutine is called, the computer must remember where to come back to. It pushes a **stack frame** onto the **call stack**. The frame stores the return address, the parameters and the local variables of that call. When the subroutine ends, its frame is popped, the return address is used to carry on in the caller, and the local variables disappear.
>
> Because the last subroutine called is the first to finish, a stack (last in, first out) is exactly the right structure. If `main` calls `f` and `f` calls `g`, the frames from bottom to top are `main`, `f`, `g`.
>
> ```python
> def g(n):
>     return n + 1
>
> def f(n):
>     local = n * 2
>     return g(local) + local
>
> print(f(5))    # 21
> ```
>
> For `f(5)`: the frame for `f` holds `n = 5` and `local = 10`. Then a frame for `g` is pushed with its own `n = 10`. It returns 11 and is popped, `f` computes $11 + 10 = 21$, and its frame is popped too.
>
> The two variables called `n` never clash, because each lives in its own frame. The stack has limited space. If calls keep being made without returning, it fills up and the program stops with a **stack overflow** error. Python guards against this by raising a `RecursionError` at a depth of about 1000 calls by default.


## 2.5 Recursion

> [!sec]- Read 2.5
> A **recursive subroutine** is one that calls itself. It needs two parts. The **base case** is an input for which the answer is known without a further recursive call. The **general case** calls the subroutine again on a smaller or simpler input, so that the base case is always reached in the end.
>
> The factorial function is defined by $0! = 1$ and $n! = n \times (n-1)!$, which turns straight into code:
>
> ```python
> def fact(n):
>     if n == 0:
>         return 1
>     return n * fact(n - 1)
>
> def total(items):
>     if len(items) == 0:
>         return 0
>     return items[0] + total(items[1:])
>
> print(fact(5), total([4, 7, 2]))   # 120 13
> ```
>
> > [!example] Tracing fact(4)
> > Winding: `fact(4)` waits for `fact(3)`, which waits for `fact(2)`, `fact(1)` and `fact(0)`.
> > The base case `fact(0)` returns 1.
> > Unwinding: $1 \times 1 = 1$, then $2 \times 1 = 2$, then $3 \times 2 = 6$, then $4 \times 6 = 24$.
> > There were 5 calls in total, so the stack held 5 frames for `fact` at its deepest point.
>
> When tracing, write out every call on the way down (**winding**) and then fill in the returned values on the way back up (**unwinding**). Always check two things: is there a base case, and does every recursive call move towards it? `fact(-1)` never reaches 0, so it overflows the stack.


## 2.6 Recursion or iteration?

> [!sec]- Read 2.6
> Any recursive algorithm can be rewritten with loops, sometimes with an explicit stack, and any loop can be rewritten recursively. The choice is a trade-off.
>
> | | Recursion | Iteration |
> |---|---|---|
> | Memory | a frame for each call | usually constant |
> | Speed | extra cost of calls and returns | normally faster |
> | Code | short when the problem is self-similar | can be longer for trees |
> | Danger | stack overflow | infinite loop |
>
> Recursion fits data that is itself recursive, such as trees (chapter 14), and divide and conquer methods such as merge sort (chapter 13). Iteration is better for simple counting.
>
> Careless recursion can also repeat work. The obvious Fibonacci function calls itself twice, so `fib(3)` is worked out again and again inside `fib(6)`:
>
> ```python
> calls = 0
>
> def fib(n):
>     global calls
>     calls = calls + 1
>     if n < 2:
>         return n
>     return fib(n - 1) + fib(n - 2)
>
> print(fib(10), calls)    # 55 177
> ```
>
> It takes 177 calls to find the 10th Fibonacci number, while a loop needs about 10 passes. Storing results that have already been worked out, called **memoisation**, removes the repeats. Chapter 31 builds on this idea.


## 2.7 Functions as values

> [!sec]- Read 2.7
> AQA includes functional programming, and the ideas are useful in Python too. A **first-class object** is anything that can be stored in a variable, passed as an argument or returned from a function. In Python, functions are first-class. A **higher-order function** takes a function as an argument, returns a function, or does both.
>
> Three higher-order functions matter most. **Map** applies a function to every item of a list and gives back the list of results. **Filter** keeps only the items for which a condition is true. **Reduce** (or fold) combines all the items into a single value by applying a function repeatedly.
>
> ```python
> from functools import reduce
> nums = [3, 8, 5, 10]
> print(list(map(lambda x: x * x, nums)))        # [9, 64, 25, 100]
> print(list(filter(lambda x: x % 2 == 0, nums)))  # [8, 10]
> print(reduce(lambda a, b: a + b, nums, 0))     # 26
> ```
>
> Applying two functions one after another is **function composition**: if $f(x) = x + 1$ and $g(x) = 2x$, then $g \circ f$ means do $f$ first, so $(g \circ f)(3) = 8$. **Partial application** fixes some of the arguments of a function to make a new function with fewer arguments. For example, fixing the first argument of `add` to 5 gives a function that adds 5.
>
> A pure function has no side effects and always gives the same result for the same arguments. That makes programs easier to reason about, and lets separate calls run on different processors safely.

## Key Terms

[[02 Definitions#Subroutine|subroutine]], [[02 Definitions#Function|function]], [[02 Definitions#Procedure|procedure]], [[02 Definitions#Parameter|parameter]], [[02 Definitions#Argument|argument]], [[02 Definitions#Scope|scope]], [[02 Definitions#Local variable|local variable]], [[02 Definitions#Global variable|global variable]], [[02 Definitions#Passing by reference|passing by reference]], [[02 Definitions#Passing by value|passing by value]], [[02 Definitions#Stack frame|stack frame]], [[02 Definitions#Recursion|recursion]], [[02 Definitions#Base case|base case]], [[02 Definitions#Higher-order function|higher-order function]]

## Summary

Subroutines split a program into named parts with their own local variables, and a subroutine that calls itself can solve a problem by solving smaller copies of it.

---
Worked problems are in [[02 Practice Questions]] and the chapter paper is [[02 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 2})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 2, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
