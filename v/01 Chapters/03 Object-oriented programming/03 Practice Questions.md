---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 3
page: "questions"
tags: ["oc/ch03", "oc/questions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 3"]]})
```

> [!tabs]
> [[03 Source Notes|Source]] [[03 Simple Notes|Simple]] [[03 Derivations|Proofs]] [[03 Flashcards|Flashcards]] **Questions** [[03 Exam Paper|Paper]] [[03 Definitions|Defs]] [[03 Equations|Eqns]] [[02 Practice Questions|◀ 2]] [[04 Practice Questions|4 ▶]]

# 3 · Practice Questions

> [!lede]
> 28 questions for chapter 3

> [!about]- How this page works
> 16 written questions (short answers, proofs, explain-why, true or false) and 12 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 3})
```

> [!list]- Show all 28 questions as one long list (for searching or printing)
> ### Question 3-1
> Define the terms class, object and attribute. [3]
>
> > [!mine]- Mark scheme
> > - A class is a blueprint for objects ✓
> > - An object is an instance of a class ✓
> > - An attribute is a variable holding data that belongs to an object ✓
>
>
> ### Question 3-2
> Explain what is meant by encapsulation and give one benefit. [3]
>
> > [!mine]- Mark scheme
> > - Attributes and methods are combined in one class ✓
> > - Data is private and accessed through public methods ✓
> > - so it cannot be put into an invalid state, or the implementation can change without affecting other code ✓
>
>
> ### Question 3-3
> Compare aggregation and composition. [3]
>
> > [!mine]- Mark scheme
> > - Both are "has a" relationships in which one object contains others ✓
> > - In aggregation the contained objects can exist without the container ✓
> > - In composition the contained objects are destroyed with the container ✓
>
>
> ### Question 3-4
> Describe how inheritance and polymorphism could be used in a program that draws different shapes. [4]
>
> > [!mine]- Mark scheme
> > - A Shape superclass holds common attributes such as position and colour ✓
> > - Subclasses such as Circle and Square inherit these ✓
> > - Each subclass overrides a draw method ✓
> > - A loop can call draw on every shape and the correct version runs ✓
>
>
> ### Question 3-5
> Why are attributes usually made private? [2]
>
> > [!mine]- Model answer
> > So that they can only be changed through methods, which can validate the new value and keep the object in a valid state.
>
>
> ### Question 3-6
> Why does polymorphism make a program easier to extend? [2]
>
> > [!mine]- Model answer
> > New classes that provide the same method can be added without changing the code that calls it.
>
>
> ### Question 3-7
> Why does inheritance reduce repeated code? [2]
>
> > [!mine]- Model answer
> > Common attributes and methods are written once in the superclass and used by every subclass.
>
>
> ### Question 3-8
> Why might composition be preferred to inheritance? [2]
>
> > [!mine]- Model answer
> > An object's parts can be swapped at run time and there is no need for a separate class for every combination of features.
>
>
> ### Question 3-9
> Why can the internal design of a well-encapsulated class be changed safely? [2]
>
> > [!mine]- Model answer
> > Other code uses only the public methods, so it is unaffected as long as those stay the same.
>
>
> ### Question 3-10
> True or false? Two objects of the same class can hold different attribute values. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Each object has its own copy of the instance attributes.
>
>
> ### Question 3-11
> True or false? A subclass can add methods that the superclass does not have. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Inheritance extends the parent as well as reusing it.
>
>
> ### Question 3-12
> True or false? Overloading and overriding mean the same thing. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Overloading is several methods with one name but different parameters; overriding replaces an inherited method.
>
>
> ### Question 3-13
> True or false? In aggregation, deleting the container also deletes the parts. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** That is composition. In aggregation the parts can exist on their own.
>
>
> ### Question 3-14
> True or false? An abstract class can be instantiated directly. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It must be inherited by a concrete class that completes it.
>
>
> ### Question 3-15
> True or false? A setter can reject an invalid value. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** This is one of the main reasons for using setters.
>
>
> ### Question 3-16
> True or false? Inheritance is suitable for modelling "a car has an engine". Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** "Has a" is association, so the car should contain an engine object.
>
>
> ### Question 3-17
>
> ```python
> class Acc:
>     def __init__(self, bal):
>         self.bal = bal
>     def pay(self, n):
>         self.bal = self.bal + n
>
> p = Acc(46)
> q = Acc(55)
> p.pay(8)
> q.pay(-10)
> print(p.bal, q.bal)
> ```
>
> Give the two values output, in order, separated by a comma. [3]
>
> > [!mine]- Worked answer
> > p and q are separate objects. p has $46 + 8 = 54$.
> > q has $55 - 10 = 45$.
> > The output is 54, 45.
> > **Answer: $\texttt{54,\ 45}$**
>
>
> ### Question 3-18
>
> ```python
> class P:
>     def f(self, x): return x + 9
> class Q(P):
>     def f(self, x): return x * 6
> class R(P):
>     pass
>
> for obj in [P(), R(), R(), Q()]:
>     print(obj.f(7))
> ```
>
> List the values output, in order, separated by commas. [3]
>
> > [!mine]- Worked answer
> > P's version gives $7 + 9 = 16$.
> > Q overrides f, giving $7 \times 6 = 42$.
> > R has no f of its own, so it inherits P's version.
> > The output is 16, 16, 16, 42.
> > **Answer: $\texttt{16,\ 16,\ 16,\ 42}$**
>
>
> ### Question 3-19
>
> ```python
> class A:
>     def g(self): return 12
>     def h(self): return self.g() * 4
> class B(A):
>     def g(self): return super().g() + 29
>
> print(A().h(), B().h())
> ```
>
> Give the two values output, in order, separated by a comma. [3]
>
> > [!mine]- Worked answer
> > For an A object, g gives 12, so h gives $12 \times 4 = 48$.
> > B inherits h, but `self.g()` finds B's own g first, which gives $12 + 29 = 41$.
> > So B's h gives $41 \times 4 = 164$, and the output is 48, 164.
> > **Answer: $\texttt{48,\ 164}$**
>
>
> ### Question 3-20
>
> ```python
> class Shape:
>     def __init__(self, w):
>         self.w = w
>         self.n = 1
> class Box(Shape):
>     def __init__(self, w, d):
>         super().__init__(w + 2)
>         self.n = self.n + d
>
> x = Box(11, 8)
> print(x.w * x.n)
> ```
>
> What is output? [3]
>
> > [!mine]- Worked answer
> > The superclass constructor sets `w` to $11 + 2 = 13$ and `n` to 1.
> > Then `n` becomes $1 + 8 = 9$.
> > The output is $13 \times 9 = 117$.
> > **Answer: $117$**
>
>
> ### Question 3-21
> Characters in a game have one of 4 ways of moving, one of 5 weapons and one of 4 kinds of armour. With composition there is one class for each option and a single `Character` class that holds one of each. How many classes are needed in total? [2]
>
> > [!mine]- Worked answer
> > Each option needs one class, so add the numbers of options.
> > $4 + 5 + 4 = 13$ option classes.
> > Adding `Character` gives 14.
> > **Answer: $14$**
>
>
> ### Question 3-22
>
> ```python
> class Acc:
>     def __init__(self, bal):
>         self.bal = bal
>     def pay(self, n):
>         self.bal = self.bal + n
>
> p = Acc(85)
> q = Acc(86)
> p.pay(10)
> q.pay(-16)
> print(p.bal, q.bal)
> ```
>
> Give the two values output, in order, separated by a comma. [3]
>
> > [!mine]- Worked answer
> > p and q are separate objects. p has $85 + 10 = 95$.
> > q has $86 - 16 = 70$.
> > The output is 95, 70.
> > **Answer: $\texttt{95,\ 70}$**
>
>
> ### Question 3-23
>
> ```python
> class P:
>     def f(self, x): return x + 3
> class Q(P):
>     def f(self, x): return x * 4
> class R(P):
>     pass
>
> for obj in [R(), Q(), P(), R()]:
>     print(obj.f(6))
> ```
>
> List the values output, in order, separated by commas. [3]
>
> > [!mine]- Worked answer
> > P's version gives $6 + 3 = 9$.
> > Q overrides f, giving $6 \times 4 = 24$.
> > R has no f of its own, so it inherits P's version.
> > The output is 9, 24, 9, 9.
> > **Answer: $\texttt{9,\ 24,\ 9,\ 9}$**
>
>
> ### Question 3-24
>
> ```python
> class A:
>     def g(self): return 20
>     def h(self): return self.g() * 4
> class B(A):
>     def g(self): return super().g() + 18
>
> print(A().h(), B().h())
> ```
>
> Give the two values output, in order, separated by a comma. [3]
>
> > [!mine]- Worked answer
> > For an A object, g gives 20, so h gives $20 \times 4 = 80$.
> > B inherits h, but `self.g()` finds B's own g first, which gives $20 + 18 = 38$.
> > So B's h gives $38 \times 4 = 152$, and the output is 80, 152.
> > **Answer: $\texttt{80,\ 152}$**
>
>
> ### Question 3-25
>
> ```python
> class Shape:
>     def __init__(self, w):
>         self.w = w
>         self.n = 1
> class Box(Shape):
>     def __init__(self, w, d):
>         super().__init__(w + 3)
>         self.n = self.n + d
>
> x = Box(11, 2)
> print(x.w * x.n)
> ```
>
> What is output? [3]
>
> > [!mine]- Worked answer
> > The superclass constructor sets `w` to $11 + 3 = 14$ and `n` to 1.
> > Then `n` becomes $1 + 2 = 3$.
> > The output is $14 \times 3 = 42$.
> > **Answer: $42$**
>
>
> ### Question 3-26
> Characters in a game have one of 5 ways of moving, one of 7 weapons and one of 3 kinds of armour. If a separate subclass is written for every combination, how many subclasses are needed? [2]
>
> > [!mine]- Worked answer
> > Each combination needs its own class, so multiply the numbers of options.
> > $5 \times 7 \times 3 = 105$, so 105 subclasses.
> > **Answer: $105$**
>
>
> ### Question 3-27
>
> ```python
> class Acc:
>     def __init__(self, bal):
>         self.bal = bal
>     def pay(self, n):
>         self.bal = self.bal + n
>
> p = Acc(26)
> q = Acc(82)
> p.pay(27)
> q.pay(-8)
> print(p.bal, q.bal)
> ```
>
> Give the two values output, in order, separated by a comma. [3]
>
> > [!mine]- Worked answer
> > p and q are separate objects. p has $26 + 27 = 53$.
> > q has $82 - 8 = 74$.
> > The output is 53, 74.
> > **Answer: $\texttt{53,\ 74}$**
>
>
> ### Question 3-28
>
> ```python
> class P:
>     def f(self, x): return x + 4
> class Q(P):
>     def f(self, x): return x * 3
> class R(P):
>     pass
>
> for obj in [R(), P(), R(), R()]:
>     print(obj.f(9))
> ```
>
> List the values output, in order, separated by commas. [3]
>
> > [!mine]- Worked answer
> > P's version gives $9 + 4 = 13$.
> > Q overrides f, giving $9 \times 3 = 27$.
> > R has no f of its own, so it inherits P's version.
> > The output is 13, 13, 13, 13.
> > **Answer: $\texttt{13,\ 13,\ 13,\ 13}$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
