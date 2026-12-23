---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 3
page: "source"
tags: ["oc/ch03", "oc/source"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 3"]]})
```

> [!tabs]
> **Source** [[03 Simple Notes|Simple]] [[03 Derivations|Proofs]] [[03 Flashcards|Flashcards]] [[03 Practice Questions|Questions]] [[03 Exam Paper|Paper]] [[03 Definitions|Defs]] [[03 Equations|Eqns]] [[02 Source Notes|◀ 2]] [[04 Source Notes|4 ▶]]

# 3 · Object-oriented programming

> [!lede]
> The full notes for chapter 3, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 3 · Source Notes
> Written for this site from the AQA and OCR A-level Computer Science specifications; read alongside Isaac Computer Science, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 3, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 3})
```

## Contents
[[#3.1 Classes and objects|3.1]] · [[#3.2 Encapsulation and information hiding|3.2]] · [[#3.3 Inheritance|3.3]] · [[#3.4 Polymorphism|3.4]] · [[#3.5 Abstract, virtual and static methods|3.5]] · [[#3.6 Aggregation, composition and class diagrams|3.6]] · [[#3.7 Design principles and choosing OOP|3.7]]

## 3.1 Classes and objects

> [!sec]- Read 3.1
> In procedural programming, data and the subroutines that use it are kept separately. In object-oriented programming (OOP) they are put together. A **class** is a blueprint that defines the attributes and methods that its objects will have. An **object** is an instance of a class, with its own values for the attributes.
>
> An **attribute** is a variable that belongs to an object and stores part of its state. A **method** is a subroutine that belongs to a class and acts on an object's data. Creating an object from a class is called **instantiation**, and it runs a special method called the **constructor**, which sets the starting values of the attributes. In Python the constructor is `__init__`; in OCR pseudocode it is `public procedure new(...)`.
>
> ```python
> class Account:
>     def __init__(self, owner, balance):
>         self.owner = owner
>         self.balance = balance
>
>     def deposit(self, amount):
>         self.balance = self.balance + amount
>
> a = Account("Asha", 100)
> b = Account("Ben", 40)
> a.deposit(25)
> print(a.balance, b.balance)   # 125 40
> ```
>
> The parameter `self` refers to the object that the method was called on. In `a.deposit(25)`, `self` is `a`, so only that account changes. Two objects of the same class share the code of the methods but have separate attribute values.
>
> A variable that holds an object really holds a **reference** to it, which is the address where the object is stored. After `c = a`, both names refer to one object, so a deposit made through `c` is seen through `a` as well.


## 3.2 Encapsulation and information hiding

> [!sec]- Read 3.2
> **Encapsulation** means combining attributes and methods into one unit, the class, and controlling access to the data from outside. The attributes are normally private, and the outside world uses public methods. Hiding the internal details in this way is called **information hiding**.
>
> A **getter** (accessor) method returns the value of a private attribute, and a **setter** (mutator) method changes it, usually after checking that the new value is allowed.
>
> | Specifier | UML symbol | Can be accessed from |
> |---|---|---|
> | Public | + | anywhere |
> | Private | - | inside the class only |
> | Protected | # | the class and its subclasses |
>
> ```python
> class Thermostat:
>     def __init__(self):
>         self.__target = 18          # private by name mangling
>
>     def get_target(self):
>         return self.__target
>
>     def set_target(self, value):
>         if 5 <= value <= 30:
>             self.__target = value
>
> t = Thermostat()
> t.set_target(21)
> t.set_target(99)          # ignored: out of range
> print(t.get_target())     # 21
> ```
>
> There are three benefits. The object can never be put into an invalid state. The internal design can be changed without breaking the code that uses the class, as long as the public methods stay the same. Faults are also easier to find, because only the class itself can alter its data.
>
> Python has no strict private attributes. A single underscore is a request to leave the attribute alone, and a double underscore renames it so that accidental access from outside fails. In the exam, follow the pseudocode keywords `private` and `public`.


## 3.3 Inheritance

> [!sec]- Read 3.3
> **Inheritance** allows a new class to take on the attributes and methods of an existing class. The existing class is the **superclass** (parent or base class) and the new one is the **subclass** (child or derived class). It describes an "is a" relationship: a savings account is an account.
>
> A subclass can use inherited methods as they are, add new attributes and methods, or replace inherited ones. Replacing an inherited method with a new version that has the same name is called **overriding**. The keyword `super` lets the subclass call the version in its parent, which avoids repeating code:
>
> ```python
> class Account:
>     def __init__(self, owner, balance):
>         self.owner = owner
>         self.balance = balance
>     def describe(self):
>         return self.owner + ": " + str(self.balance)
>
> class Savings(Account):
>     def __init__(self, owner, balance, rate):
>         super().__init__(owner, balance)
>         self.rate = rate
>     def add_interest(self):
>         self.balance += self.balance * self.rate // 100
>     def describe(self):
>         return super().describe() + " at " + str(self.rate) + "%"
>
> s = Savings("Asha", 200, 5)
> s.add_interest()
> print(s.describe())        # Asha: 210 at 5%
> ```
>
> Private members of the parent are not directly accessible in the subclass, even though the object does contain them. Use a protected attribute or a getter when a subclass needs to see the value.
>
> The main benefit is reuse: common code is written once in the superclass. The cost is tight coupling, as a change to the superclass affects every subclass below it.


## 3.4 Polymorphism

> [!sec]- Read 3.4
> **Polymorphism** means that objects of different classes can respond to the same method call in their own way. The word means "many forms". Code that uses the objects does not need to know which class each one belongs to.
>
> ```python
> class Shape:
>     def area(self):
>         return 0
>
> class Rectangle(Shape):
>     def __init__(self, w, h):
>         self.w, self.h = w, h
>     def area(self):
>         return self.w * self.h
>
> class Triangle(Shape):
>     def __init__(self, base, height):
>         self.base, self.height = base, height
>     def area(self):
>         return self.base * self.height / 2
>
> shapes = [Rectangle(3, 4), Triangle(6, 5), Shape()]
> print([s.area() for s in shapes])     # [12, 15.0, 0]
> ```
>
> The loop calls `s.area()` on every item, and the version that runs depends on the object's actual class. A new class such as `Circle` could be added without changing the loop. Without polymorphism, there would have to be a long `if` statement testing the type of each shape.
>
> > [!example] Which method runs?
> > Class `A` defines `go()` and `stop()`. Class `B` inherits from `A` and overrides `go()`.
> > For `x = B()`, the call `x.go()` finds `go` in `B`, so the version in `B` runs.
> > The call `x.stop()` finds no `stop` in `B`, so the search moves up to `A` and the version there runs.
>
> **Overloading** is different from overriding: it means having several methods with the same name but different parameters in one class. Java and C# support it. Python does not, but default parameter values do much the same job.


## 3.5 Abstract, virtual and static methods

> [!sec]- Read 3.5
> AQA names three special kinds of method. An **abstract method** has a name and parameters but no body, so every concrete subclass must supply its own version. A **virtual method** has a body but may be overridden in a subclass. A **static method** belongs to the class itself, so it can be called without creating an object.
>
> An **abstract class** is one that cannot be instantiated because it contains at least one abstract method or is declared abstract. It exists only to be inherited from. In Python every ordinary method is virtual, and the `abc` module supplies abstract classes:
>
> ```python
> from abc import ABC, abstractmethod
>
> class Animal(ABC):
>     @abstractmethod
>     def sound(self):
>         pass
>
>     @staticmethod
>     def kingdom():
>         return "Animalia"
>
> class Dog(Animal):
>     def sound(self):
>         return "woof"
>
> print(Animal.kingdom(), Dog().sound())   # Animalia woof
> try:
>     Animal()
> except TypeError:
>     print("cannot instantiate Animal")   # cannot instantiate Animal
> ```
>
> An **interface** is a list of methods that a class promises to provide, with no code for them. Two unrelated classes can implement the same interface, and any code written for the interface works with both.
>
> These ideas matter most in large projects. A team can agree the interface first, then different programmers can write the classes behind it at the same time. OCR questions stay with classes, objects, methods, attributes, inheritance, encapsulation and polymorphism, so this section is mainly for AQA.


## 3.6 Aggregation, composition and class diagrams

> [!sec]- Read 3.6
> Not every relationship is "is a". A car **has an** engine. **Association** describes a "has a" relationship, where one object uses or contains others. AQA separates it into two kinds:
>
> - **Aggregation** is a weak "has a" relationship, in which the contained objects can exist without the container. A team has players, and the players still exist if the team is disbanded.
> - **Composition** is a strong "has a" relationship, in which the contained objects are destroyed when the container is destroyed. A house has rooms, and there are no rooms without the house.
>
> A **class diagram** shows the classes in a system and the relationships between them. Each class is a box with three parts: name, attributes and methods. The symbols `+`, `-` and `#` show the access level.
>
> | Relationship | How it is drawn |
> |---|---|
> | Inheritance | line with a hollow triangle pointing to the superclass |
> | Aggregation | line with a hollow diamond at the container |
> | Composition | line with a filled diamond at the container |
>
> > [!example] Choosing the relationship
> > A library system has `Book`, `EBook`, `Library` and `Chapter`.
> > An `EBook` is a `Book`: inheritance.
> > A `Library` has `Book` objects that could be moved to another library: aggregation.
> > A `Book` has `Chapter` objects that make no sense without it: composition.


## 3.7 Design principles and choosing OOP

> [!sec]- Read 3.7
> AQA lists three design principles. **Encapsulate what varies** means putting the parts of a program likely to change into their own classes, so that a change affects little else. **Favour composition over inheritance** means building an object from other objects where possible, because the parts can be swapped while the program runs. **Program to interfaces, not implementation** means that code should depend on the methods an object offers and not on which exact class it is.
>
> The case for composition is clear in a game. Suppose there are walking, flying and swimming enemies that may be armed or unarmed. With inheritance alone, a class is needed for each combination, giving $3 \times 2 = 6$. With composition, an enemy holds one movement object and one weapon object, which needs only $3 + 2 = 5$ small classes and one `Enemy` class. Adding more options makes the gap grow quickly.
>
> ```python
> class Walk:
>     def move(self): return "walks"
> class Fly:
>     def move(self): return "flies"
>
> class Enemy:
>     def __init__(self, mover):
>         self.mover = mover
>     def act(self):
>         return "Enemy " + self.mover.move()
>
> e = Enemy(Walk())
> print(e.act())        # Enemy walks
> e.mover = Fly()
> print(e.act())        # Enemy flies
> ```
>
> OOP suits large systems with many kinds of related things, long lifetimes and teams of programmers. For a short script, the extra structure costs more than it gives, and procedural code is clearer. OOP programs may also use a little more memory and time, because method calls have to be looked up.

## Key Terms

[[03 Definitions#Class|class]], [[03 Definitions#Object|object]], [[03 Definitions#Attribute|attribute]], [[03 Definitions#Method|method]], [[03 Definitions#Constructor|constructor]], [[03 Definitions#Instantiation|instantiation]], [[03 Definitions#Encapsulation|encapsulation]], [[03 Definitions#Inheritance|inheritance]], [[03 Definitions#Overriding|overriding]], [[03 Definitions#Polymorphism|polymorphism]], [[03 Definitions#Aggregation|aggregation]], [[03 Definitions#Composition|composition]], [[03 Definitions#Abstract method|abstract method]], [[03 Definitions#Static method|static method]]

## Summary

Object-oriented programming models a system as objects that bundle data with the methods that work on it, with classes as the blueprints.

---
Worked problems are in [[03 Practice Questions]] and the chapter paper is [[03 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 3})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 3, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
