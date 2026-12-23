---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 3
page: "flashcards"
tags: ["oc/ch03", "oc/flashcards"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 3"]]})
```

> [!tabs]
> [[03 Source Notes|Source]] [[03 Simple Notes|Simple]] [[03 Derivations|Proofs]] **Flashcards** [[03 Practice Questions|Questions]] [[03 Exam Paper|Paper]] [[03 Definitions|Defs]] [[03 Equations|Eqns]] [[02 Flashcards|◀ 2]] [[04 Flashcards|4 ▶]]

# 3 · Flashcards

> [!lede]
> 81 flashcards for chapter 3. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch03/definitions
Define: Class::A blueprint that defines the attributes and methods shared by all objects of that type.
Define: Object::An instance of a class, with its own values for the attributes.
Define: Attribute::A variable that belongs to an object and stores part of its state.
Define: Method::A subroutine that belongs to a class and acts on its objects.
Define: Constructor::The method that runs when an object is created and sets its initial attribute values.
Define: Instantiation::The process of creating an object from a class.
Define: Encapsulation::Keeping attributes and methods together in a class and controlling outside access to the data.
Define: Inheritance::A relationship in which a subclass takes on the attributes and methods of a superclass.
Define: Overriding::Giving a subclass its own version of a method that it would otherwise inherit.
Define: Polymorphism::The ability of objects of different classes to respond to the same method call in their own way.
Define: Aggregation::A weak "has a" relationship in which the contained objects can exist without the container.
Define: Composition::A strong "has a" relationship in which the contained objects are destroyed with the container.
Define: Abstract method::A method declared without a body, which concrete subclasses must supply.
Define: Static method::A method that belongs to the class itself and can be called without creating an object.

## Name the term
#flashcards/oc/ch03/terms
Which term means: A blueprint that defines the attributes and methods shared by all objects of that type.::Class
Which term means: An instance of a class, with its own values for the attributes.::Object
Which term means: A variable that belongs to an object and stores part of its state.::Attribute
Which term means: A subroutine that belongs to a class and acts on its objects.::Method
Which term means: The method that runs when an object is created and sets its initial attribute values.::Constructor
Which term means: The process of creating an object from a class.::Instantiation
Which term means: Keeping attributes and methods together in a class and controlling outside access to the data.::Encapsulation
Which term means: A relationship in which a subclass takes on the attributes and methods of a superclass.::Inheritance
Which term means: Giving a subclass its own version of a method that it would otherwise inherit.::Overriding
Which term means: The ability of objects of different classes to respond to the same method call in their own way.::Polymorphism
Which term means: A weak "has a" relationship in which the contained objects can exist without the container.::Aggregation
Which term means: A strong "has a" relationship in which the contained objects are destroyed with the container.::Composition
Which term means: A method declared without a body, which concrete subclasses must supply.::Abstract method
Which term means: A method that belongs to the class itself and can be called without creating an object.::Static method

## Equations
#flashcards/oc/ch03/equations
State the formula for: Members of a subclass::$M_{\text{sub}} = M_{\text{super}} \cup M_{\text{new}}$
In $M_{\text{sub}} = M_{\text{super}} \cup M_{\text{new}}$, what does each symbol mean?::$M_{\text{sub}}$ = names available in the subclass, $M_{\text{super}}$ = names inherited, $M_{\text{new}}$ = names defined in the subclass itself
When do you use: Members of a subclass?::Use for listing what an object can do. An overridden name appears once, with the subclass version.
State the formula for: Attribute values stored::$V = n \times a$
In $V = n \times a$, what does each symbol mean?::$V$ = attribute values held in memory, $n$ = number of objects, $a$ = instance attributes per object
When do you use: Attribute values stored?::Use to see that objects have separate data while the method code is stored once.
State the formula for: Inheritance against composition::$\text{inheritance: } p \times q \qquad \text{composition: } p + q$
In $\text{inheritance: } p \times q \qquad \text{composition: } p + q$, what does each symbol mean?::$p$ = options for one feature, $q$ = options for a second independent feature
When do you use: Inheritance against composition?::Use to explain why composition needs fewer classes when features combine freely.

## Key facts
#flashcards/oc/ch03/facts
What is the difference between a class and an object?::A class is the blueprint; an object is an instance built from it with its own data.
What does the constructor do?::It runs when an object is created and sets the initial attribute values.
What does `self` refer to in a Python method?::The object on which the method was called.
What is a getter?::A public method that returns the value of a private attribute.
What does the UML symbol # mean?::Protected: accessible in the class and its subclasses.
What relationship does inheritance model?::"Is a", for example a van is a vehicle.
What is overriding?::Writing a new version of an inherited method in the subclass.
What does `super().__init__(...)` do?::Runs the constructor of the superclass so its attributes are set up.
Aggregation or composition: the parts cannot exist without the whole?::Composition.
Why can an abstract class not be instantiated?::It is incomplete, because at least one of its methods may have no body.
What does "program to interfaces, not implementation" mean?::Depend on the methods an object offers, not on its exact class.

## Explain why
#flashcards/oc/ch03/why
Why are attributes usually made private?::So that they can only be changed through methods, which can validate the new value and keep the object in a valid state.
Why does polymorphism make a program easier to extend?::New classes that provide the same method can be added without changing the code that calls it.
Why does inheritance reduce repeated code?::Common attributes and methods are written once in the superclass and used by every subclass.
Why might composition be preferred to inheritance?::An object's parts can be swapped at run time and there is no need for a separate class for every combination of features.
Why can the internal design of a well-encapsulated class be changed safely?::Other code uses only the public methods, so it is unaffected as long as those stay the same.

## True or false
#flashcards/oc/ch03/truefalse
True or false: Two objects of the same class can hold different attribute values.::True. Each object has its own copy of the instance attributes.
True or false: A subclass can add methods that the superclass does not have.::True. Inheritance extends the parent as well as reusing it.
True or false: Overloading and overriding mean the same thing.::False. Overloading is several methods with one name but different parameters; overriding replaces an inherited method.
True or false: In aggregation, deleting the container also deletes the parts.::False. That is composition. In aggregation the parts can exist on their own.
True or false: An abstract class can be instantiated directly.::False. It must be inherited by a concrete class that completes it.
True or false: A setter can reject an invalid value.::True. This is one of the main reasons for using setters.
True or false: Inheritance is suitable for modelling "a car has an engine".::False. "Has a" is association, so the car should contain an engine object.

## Quick questions
#flashcards/oc/ch03/mcq
`c = a`, where `a` holds an object. What is true now?::`a` and `c` refer to the same object (Assignment copies the reference, not the object.)
Which OOP idea lets a subclass replace an inherited method?::Overriding (Overriding gives the subclass its own version with the same name.)
A `Hotel` object creates its `Room` objects, and they are destroyed with it. What is this relationship?::Composition (The parts do not outlive the whole, which is the test for composition.)
Which statement about a static method is right?::It can be called without creating an object (It belongs to the class itself and has no `self`.)
`Cat` and `Dog` both inherit from `Pet` and both have their own `speak()`. Calling `p.speak()` for each `p` in a mixed list shows what?::Polymorphism (The same call runs different code depending on each object's class.)
How does a subclass normally access a private attribute of its superclass?::Through a public or protected method of the superclass (The value is stored in the object, but only the superclass's own methods can touch it.)
What does the constructor do?::Sets up a new object's attributes (It is called automatically at instantiation.)
A class diagram box shows `- balance: Integer`. What does the minus sign mean?::The attribute is private (Plus is public, minus is private and hash is protected.)

## Cause and effect
#flashcards/oc/ch03/cause
What does this lead to: An attribute is public?::Any code can set it to an invalid value.
What does this lead to: A method is added to a superclass?::Every subclass inherits it.
What does this lead to: A subclass constructor does not call the superclass constructor?::The inherited attributes are never set up.
What does this lead to: A second variable is assigned an existing object?::Both names refer to one object, so changes through either are seen by both.
What does this lead to: A concrete subclass does not provide an abstract method?::It cannot be instantiated.
What does this lead to: The features of a game character are modelled only by inheritance?::The number of classes grows with every combination of features.

## Common mistakes
#flashcards/oc/ch03/mistakes
What is wrong with: "An object is a template for a class."::It is the other way round: a class is the template and an object is an instance of it.
What is wrong with: "Polymorphism means a class has many objects."::It means different classes respond to the same method call in their own ways.
What is wrong with: "Inheritance should be used for "has a" relationships."::"Has a" is association. Inheritance is for "is a".
What is wrong with: "Private attributes do not exist in subclass objects."::They are there, but can only be reached through the superclass's methods.
What is wrong with: "Overriding deletes the method in the superclass."::The superclass is unchanged; only objects of the subclass use the new version.

## Sequences
#flashcards/oc/ch03/order
Put in order: Creating an object::The program calls the class name with arguments → Memory is set aside for the new object → The constructor is called with the arguments → The attributes are given their initial values → A reference to the object is returned and stored in a variable
Put in order: Finding which method to run::Start at the actual class of the object → Look for a method with that name in the class → If it is not there, move up to the superclass → Run the first matching method found → Report an error if the top of the hierarchy is reached with no match

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
