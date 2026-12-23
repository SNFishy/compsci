---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 2
page: "flashcards"
tags: ["oc/ch02", "oc/flashcards"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 2"]]})
```

> [!tabs]
> [[02 Source Notes|Source]] [[02 Simple Notes|Simple]] [[02 Derivations|Proofs]] **Flashcards** [[02 Practice Questions|Questions]] [[02 Exam Paper|Paper]] [[02 Definitions|Defs]] [[02 Equations|Eqns]] [[01 Flashcards|◀ 1]] [[03 Flashcards|3 ▶]]

# 2 · Flashcards

> [!lede]
> 83 flashcards for chapter 2. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch02/definitions
Define: Subroutine::A named block of code that performs one task and can be called from elsewhere in a program.
Define: Function::A subroutine that returns a value to the place where it was called.
Define: Procedure::A subroutine that carries out a task without returning a value.
Define: Parameter::A variable in a subroutine's definition that receives a value when the subroutine is called.
Define: Argument::The actual value passed to a subroutine in a particular call.
Define: Scope::The part of a program in which a variable can be used.
Define: Local variable::A variable declared inside a subroutine that exists only while the subroutine is running.
Define: Global variable::A variable declared in the main program that can be accessed from anywhere in it.
Define: Passing by reference::Giving a subroutine the address of the argument, so that changes affect the original.
Define: Passing by value::Giving a subroutine a copy of the argument, so that the original is unchanged.
Define: Stack frame::The block of data pushed onto the call stack for one call, holding its return address, parameters and local variables.
Define: Recursion::A technique in which a subroutine calls itself to solve a smaller version of the same problem.
Define: Base case::An input to a recursive subroutine that is solved without a further recursive call.
Define: Higher-order function::A function that takes a function as an argument or returns a function as its result.

## Name the term
#flashcards/oc/ch02/terms
Which term means: A named block of code that performs one task and can be called from elsewhere in a program.::Subroutine
Which term means: A subroutine that returns a value to the place where it was called.::Function
Which term means: A subroutine that carries out a task without returning a value.::Procedure
Which term means: A variable in a subroutine's definition that receives a value when the subroutine is called.::Parameter
Which term means: The actual value passed to a subroutine in a particular call.::Argument
Which term means: The part of a program in which a variable can be used.::Scope
Which term means: A variable declared inside a subroutine that exists only while the subroutine is running.::Local variable
Which term means: A variable declared in the main program that can be accessed from anywhere in it.::Global variable
Which term means: Giving a subroutine the address of the argument, so that changes affect the original.::Passing by reference
Which term means: Giving a subroutine a copy of the argument, so that the original is unchanged.::Passing by value
Which term means: The block of data pushed onto the call stack for one call, holding its return address, parameters and local variables.::Stack frame
Which term means: A technique in which a subroutine calls itself to solve a smaller version of the same problem.::Recursion
Which term means: An input to a recursive subroutine that is solved without a further recursive call.::Base case
Which term means: A function that takes a function as an argument or returns a function as its result.::Higher-order function

## Equations
#flashcards/oc/ch02/equations
State the formula for: Factorial::$n! = \begin{cases} 1 & n = 0 \\ n \times (n-1)! & n > 0 \end{cases}$
In $n! = \begin{cases} 1 & n = 0 \\ n \times (n-1)! & n > 0 \end{cases}$, what does each symbol mean?::$n$ = non-negative whole number
When do you use: Factorial?::Use when writing or tracing the standard recursive example.
State the formula for: Fibonacci numbers::$F(n) = F(n-1) + F(n-2), \quad F(0) = 0, \ F(1) = 1$
In $F(n) = F(n-1) + F(n-2), \quad F(0) = 0, \ F(1) = 1$, what does each symbol mean?::$n$ = position in the sequence, $F(n)$ = value at that position
When do you use: Fibonacci numbers?::Use when a recursive function has two base cases and two recursive calls.
State the formula for: Calls made by simple recursion::$C = n + 1$
In $C = n + 1$, what does each symbol mean?::$C$ = total number of calls, $n$ = starting argument that falls by 1 each time until it reaches a base case of 0
When do you use: Calls made by simple recursion?::Use for the number of stack frames needed by a function such as factorial.
State the formula for: Composition of functions::$(g \circ f)(x) = g(f(x))$
In $(g \circ f)(x) = g(f(x))$, what does each symbol mean?::$f$ = function applied first, $g$ = function applied second, $x$ = input
When do you use: Composition of functions?::Use when combining two functions into one (AQA functional programming).

## Key facts
#flashcards/oc/ch02/facts
What is the difference between a function and a procedure?::A function returns a value; a procedure does not.
What is the difference between a parameter and an argument?::A parameter is the variable in the definition; an argument is the value passed in a call.
What does a stack frame hold?::The return address, the parameters and the local variables of one call.
What two things must a recursive subroutine have?::A base case, and a general case that moves towards it.
What error happens when recursion never reaches a base case?::Stack overflow (a `RecursionError` in Python).
What happens to local variables when a subroutine ends?::Their memory is freed and they no longer exist.
How many calls does `fact(6)` make if the base case is `n == 0`?::7: for 6, 5, 4, 3, 2, 1 and 0.
What does `map(f, items)` do?::Applies `f` to every item and gives the results.
What does `filter(p, items)` do?::Keeps only the items for which `p` is true.
What is a side effect?::A change made by a subroutine outside itself, such as altering a global variable.

## Explain why
#flashcards/oc/ch02/why
Why are local variables usually better than global variables?::A local variable can only be changed in its own subroutine, so the subroutine is self-contained, reusable and easier to debug.
Why is a stack used to manage subroutine calls?::The subroutine called last must finish first, and a stack is last in, first out, so the correct return address is always on top.
Why might a recursive solution fail when an iterative one works?::Each call adds a stack frame, so a deep recursion can use up the stack, while a loop uses a fixed amount of memory.
Why might a large array be passed by reference?::Only the address is sent, so no time or memory is spent copying the whole array.
Why is the simple recursive Fibonacci function slow?::Each call makes two more, and the same values are calculated many times over.

## True or false
#flashcards/oc/ch02/truefalse
True or false: A function can call another function.::True. Each call adds its own frame to the call stack.
True or false: A local variable keeps its value between one call of the subroutine and the next.::False. It is destroyed when the subroutine ends and created again next time.
True or false: Every recursive algorithm can be rewritten using iteration.::True. An explicit stack may be needed, but it can always be done.
True or false: A recursive function must have exactly one base case.::False. It needs at least one. Fibonacci has two.
True or false: Passing by value lets the subroutine change the caller's variable.::False. The subroutine works on a copy.
True or false: The number of stack frames grows as a recursion winds and falls as it unwinds.::True. Frames are pushed on each call and popped on each return.
True or false: In Python, functions can be passed as arguments to other functions.::True. They are first-class objects.

## Quick questions
#flashcards/oc/ch02/mcq
A subroutine has its own variable `x`, and the main program also has a variable `x`. What happens when the subroutine assigns to its local `x`?::Only the local `x` changes (The local variable hides the global one while the subroutine runs.)
What does this return for `f(3)`: `def f(n): return 0 if n == 0 else n + f(n - 1)`?::6 ($3 + 2 + 1 + 0 = 6$.)
Which item is NOT stored in a stack frame?::The source code of the subroutine (The code itself is stored once in memory; frames hold only the data of each call.)
`procedure p(x : byRef)` adds 1 to `x`. After `a = 7` and `p(a)`, what is `a`?::8 (By reference passes the address of `a`, so the original value changes.)
What does `list(filter(lambda x: x > 4, [2, 5, 4, 9]))` give?::[5, 9] (Filter keeps the items themselves where the condition is true, and 4 is not greater than 4.)
Which is always an advantage of iteration over simple recursion?::It does not need a new stack frame for each repeat (Loops can run forever and can be longer to write, but they do not use up stack frames.)
A function reaches the end without a `return` in Python. What does the call give?::None (Every Python call gives a value, and the default is `None`.)
If $f(x) = x^2$ and $g(x) = x + 3$, what is $(g \circ f)(2)$?::7 ($f$ is applied first: $f(2) = 4$, then $g(4) = 7$.)

## Cause and effect
#flashcards/oc/ch02/cause
What does this lead to: A recursive function has no base case?::Frames keep being pushed until the stack overflows.
What does this lead to: A subroutine changes a global variable?::Other parts of the program may see an unexpected value.
What does this lead to: A list is appended to inside a Python function?::The caller's list changes too, because both names refer to the same object.
What does this lead to: The keyword `return` is left out of a Python function?::The call gives `None`.
What does this lead to: A large record is passed by value?::Time and memory are spent copying it.
What does this lead to: A subroutine ends?::Its stack frame is popped and its local variables are destroyed.

## Common mistakes
#flashcards/oc/ch02/mistakes
What is wrong with: "A function and a procedure are the same thing."::A function returns a value and can be used in an expression; a procedure does not return a value.
What is wrong with: "Recursion is always faster than iteration."::Calls have a cost, so recursion is usually slower and uses more memory. It is chosen for clarity.
What is wrong with: "The base case is the first call that is made."::The base case is the last call on the way down: the one that needs no further calls.
What is wrong with: "A local variable can be used anywhere once the subroutine has been called."::It can only be used inside that subroutine, and is destroyed when it ends.
What is wrong with: "$(g \circ f)(x)$ means apply $g$ first."::The function nearest the input goes first, so it means $g(f(x))$.

## Sequences
#flashcards/oc/ch02/order
Put in order: What happens when a subroutine is called::The arguments are evaluated → A stack frame holding the return address, parameters and local variables is pushed → The body of the subroutine runs → The return value is made ready → The stack frame is popped → Execution continues from the return address in the caller
Put in order: Evaluating fact(3) with base case 0::fact(3) is called → fact(2) is called → fact(1) is called → fact(0) is called and returns 1 → fact(1) returns 1 → fact(2) returns 2 → fact(3) returns 6

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
