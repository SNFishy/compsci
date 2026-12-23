---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 2
page: "questions"
tags: ["oc/ch02", "oc/questions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 2"]]})
```

> [!tabs]
> [[02 Source Notes|Source]] [[02 Simple Notes|Simple]] [[02 Derivations|Proofs]] [[02 Flashcards|Flashcards]] **Questions** [[02 Exam Paper|Paper]] [[02 Definitions|Defs]] [[02 Equations|Eqns]] [[01 Practice Questions|◀ 1]] [[03 Practice Questions|3 ▶]]

# 2 · Practice Questions

> [!lede]
> 30 questions for chapter 2

> [!about]- How this page works
> 16 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 2})
```

> [!list]- Show all 30 questions as one long list (for searching or printing)
> ### Question 2-1
> State three benefits of using subroutines in a large program. [3]
>
> > [!mine]- Mark scheme
> > - Code can be reused without being rewritten ✓
> > - Each subroutine can be tested separately ✓
> > - The work can be shared between programmers, or the program is easier to read and maintain ✓
>
>
> ### Question 2-2
> Compare passing by value with passing by reference. [4]
>
> > [!mine]- Mark scheme
> > - By value passes a copy of the data ✓
> > - so changes in the subroutine do not affect the original ✓
> > - By reference passes the address of the data ✓
> > - so changes in the subroutine do affect the original ✓
>
>
> ### Question 2-3
> Describe how the call stack is used when a subroutine is called and then finishes. [4]
>
> > [!mine]- Mark scheme
> > - A stack frame is pushed when the subroutine is called ✓
> > - It holds the return address ✓
> > - and the parameters and local variables ✓
> > - When the subroutine ends the frame is popped and execution continues from the return address ✓
>
>
> ### Question 2-4
> Explain what is meant by a base case and why it is needed. [2]
>
> > [!mine]- Mark scheme
> > - It is an input for which the answer is given without another recursive call ✓
> > - Without it the calls would never stop, causing a stack overflow ✓
>
>
> ### Question 2-5
> Why are local variables usually better than global variables? [2]
>
> > [!mine]- Model answer
> > A local variable can only be changed in its own subroutine, so the subroutine is self-contained, reusable and easier to debug.
>
>
> ### Question 2-6
> Why is a stack used to manage subroutine calls? [2]
>
> > [!mine]- Model answer
> > The subroutine called last must finish first, and a stack is last in, first out, so the correct return address is always on top.
>
>
> ### Question 2-7
> Why might a recursive solution fail when an iterative one works? [2]
>
> > [!mine]- Model answer
> > Each call adds a stack frame, so a deep recursion can use up the stack, while a loop uses a fixed amount of memory.
>
>
> ### Question 2-8
> Why might a large array be passed by reference? [2]
>
> > [!mine]- Model answer
> > Only the address is sent, so no time or memory is spent copying the whole array.
>
>
> ### Question 2-9
> Why is the simple recursive Fibonacci function slow? [2]
>
> > [!mine]- Model answer
> > Each call makes two more, and the same values are calculated many times over.
>
>
> ### Question 2-10
> True or false? A function can call another function. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Each call adds its own frame to the call stack.
>
>
> ### Question 2-11
> True or false? A local variable keeps its value between one call of the subroutine and the next. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It is destroyed when the subroutine ends and created again next time.
>
>
> ### Question 2-12
> True or false? Every recursive algorithm can be rewritten using iteration. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** An explicit stack may be needed, but it can always be done.
>
>
> ### Question 2-13
> True or false? A recursive function must have exactly one base case. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It needs at least one. Fibonacci has two.
>
>
> ### Question 2-14
> True or false? Passing by value lets the subroutine change the caller's variable. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** The subroutine works on a copy.
>
>
> ### Question 2-15
> True or false? The number of stack frames grows as a recursion winds and falls as it unwinds. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Frames are pushed on each call and popped on each return.
>
>
> ### Question 2-16
> True or false? In Python, functions can be passed as arguments to other functions. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** They are first-class objects.
>
>
> ### Question 2-17
>
> ```python
> def f(n):
>     if n == 0:
>         return 1
>     return 3 * f(n - 1) - 1
>
> print(f(5))
> ```
>
> What is output? [3]
>
> > [!mine]- Worked answer
> > Base case: f(0) = 1.
> > f(1) = 2.
> > f(2) = 5.
> > f(3) = 14.
> > f(4) = 41.
> > f(5) = 122, so the output is 122.
> > **Answer: $122$**
>
>
> ### Question 2-18
>
> ```python
> def g(a, b):
>     if b == 0:
>         return 0
>     if b % 2 == 1:
>         return a + g(a * 2, b // 2)
>     return g(a * 2, b // 2)
>
> print(g(9, 11))
> ```
>
> What is output? [3]
>
> > [!mine]- Worked answer
> > The calls are g(9, 11), g(18, 5), g(36, 2), g(72, 1), g(144, 0).
> > The last call is the base case, and the results are then passed back up.
> > The output is 99.
> > **Answer: $99$**
>
>
> ### Question 2-19
>
> ```python
> def h(n):
>     if n <= 0:
>         return n
>     return h(n - 2) + 1
> ```
>
> How many calls of `h` are made in total when `h(14)` is evaluated, counting the first call? [2]
>
> > [!mine]- Worked answer
> > The argument falls by 2 each time: 14, 12, 10, 8, 6, 4, 2, 0.
> > The calls stop when the argument is 0 or less.
> > That is 8 calls.
> > **Answer: $8$**
>
>
> ### Question 2-20
>
> ```python
> def t(n):
>     if n < 3:
>         return 1
>     return t(n - 2) + t(n - 3) + 2
>
> print(t(7))
> ```
>
> What is output? [4]
>
> > [!mine]- Worked answer
> > For n below 3 the value is 1.
> > t(3) = 1 + 1 + 2 = 4.
> > t(4) = 1 + 1 + 2 = 4.
> > t(5) = 4 + 1 + 2 = 7.
> > t(6) = 4 + 4 + 2 = 10.
> > t(7) = 7 + 4 + 2 = 13.
> > **Answer: $13$**
>
>
> ### Question 2-21
>
> ```python
> x = 18
>
> def f(y):
>     global x
>     x = y * 3
>     return x + 2
>
> z = f(4)
> print(x, z)
> ```
>
> Give the two values output, in order, separated by a comma. [3]
>
> > [!mine]- Worked answer
> > Inside f, x becomes $4 \times 3 = 12$ and the function returns $12 + 2 = 14$.
> > `global x` means the main program's x is changed.
> > The output is 12, 14.
> > **Answer: $\texttt{12,\ 14}$**
>
>
> ### Question 2-22
>
> ```text
> procedure change(x : byRef, y : byRef)
>     x = x + 9
>     y = y * 2 + x
> endprocedure
>
> a = 10
> b = 7
> change(a, b)
> print(a, b)
> ```
>
> Give the values of a and b that are output, in order, separated by a comma. [3]
>
> > [!mine]- Worked answer
> > Inside the procedure x becomes 19, and y becomes $7 \times 2 + 19 = 33$.
> > x is passed by reference, so a changes to 19.
> > y is passed by reference, so b changes to 33.
> > The output is 19, 33.
> > **Answer: $\texttt{19,\ 33}$**
>
>
> ### Question 2-23
>
> ```python
> nums = [1, 5, 2, 9, 12]
> a = map(lambda x: x * 5, nums)
> b = filter(lambda x: x % 2 == 0, a)
> print(sum(b))
> ```
>
> What is output? [3]
>
> > [!mine]- Worked answer
> > map gives [5, 25, 10, 45, 60].
> > filter keeps the even values: [10, 60].
> > The sum is 70.
> > **Answer: $70$**
>
>
> ### Question 2-24
> $f(x) = 5x + 4$ and $g(x) = x^2 - 2$. Find $(f \circ g)(2)$. [2]
>
> > [!mine]- Worked answer
> > $f \circ g$ means apply g first.
> > $g(2) = 2$.
> > $f(2) = 14$.
> > **Answer: $14$**
>
>
> ### Question 2-25
>
> ```python
> def f(n):
>     if n == 0:
>         return 5
>     return f(n - 1) + 4 * n
>
> print(f(4))
> ```
>
> What is output? [3]
>
> > [!mine]- Worked answer
> > Base case: f(0) = 5.
> > f(1) = 9.
> > f(2) = 17.
> > f(3) = 29.
> > f(4) = 45, so the output is 45.
> > **Answer: $45$**
>
>
> ### Question 2-26
>
> ```python
> def g(a, b):
>     if b == 0:
>         return 0
>     if b % 2 == 1:
>         return a + g(a * 2, b // 2)
>     return g(a * 2, b // 2)
>
> print(g(6, 18))
> ```
>
> What is output? [3]
>
> > [!mine]- Worked answer
> > The calls are g(6, 18), g(12, 9), g(24, 4), g(48, 2), g(96, 1), g(192, 0).
> > The last call is the base case, and the results are then passed back up.
> > The output is 108.
> > **Answer: $108$**
>
>
> ### Question 2-27
>
> ```python
> def h(n):
>     if n <= 1:
>         return n
>     return h(n - 1) + 1
> ```
>
> How many calls of `h` are made in total when `h(39)` is evaluated, counting the first call? [2]
>
> > [!mine]- Worked answer
> > The argument falls by 1 each time: 39, 38, 37, ..., 1.
> > The calls stop when the argument is 1 or less.
> > That is 39 calls.
> > **Answer: $39$**
>
>
> ### Question 2-28
>
> ```python
> def t(n):
>     if n < 1:
>         return 2
>     return t(n - 1) + t(n - 1) + 1
>
> print(t(8))
> ```
>
> What is output? [4]
>
> > [!mine]- Worked answer
> > For n below 1 the value is 2.
> > t(1) = 2 + 2 + 1 = 5.
> > t(2) = 5 + 5 + 1 = 11.
> > t(3) = 11 + 11 + 1 = 23.
> > t(4) = 23 + 23 + 1 = 47.
> > t(5) = 47 + 47 + 1 = 95.
> > t(6) = 95 + 95 + 1 = 191.
> > t(7) = 191 + 191 + 1 = 383.
> > t(8) = 383 + 383 + 1 = 767.
> > **Answer: $767$**
>
>
> ### Question 2-29
>
> ```python
> x = 14
>
> def f(y):
>     global x
>     x = y * 3
>     return x + 7
>
> z = f(9)
> print(x, z)
> ```
>
> Give the two values output, in order, separated by a comma. [3]
>
> > [!mine]- Worked answer
> > Inside f, x becomes $9 \times 3 = 27$ and the function returns $27 + 7 = 34$.
> > `global x` means the main program's x is changed.
> > The output is 27, 34.
> > **Answer: $\texttt{27,\ 34}$**
>
>
> ### Question 2-30
>
> ```text
> procedure change(x : byRef, y : byVal)
>     x = x + 4
>     y = y * 3 + x
> endprocedure
>
> a = 6
> b = 15
> change(a, b)
> print(a, b)
> ```
>
> Give the values of a and b that are output, in order, separated by a comma. [3]
>
> > [!mine]- Worked answer
> > Inside the procedure x becomes 10, and y becomes $15 \times 3 + 10 = 55$.
> > x is passed by reference, so a changes to 10.
> > y is passed by value, so b stays at 15.
> > The output is 10, 15.
> > **Answer: $\texttt{10,\ 15}$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
