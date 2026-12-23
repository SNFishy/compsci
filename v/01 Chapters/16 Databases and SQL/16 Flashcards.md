---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 16
page: "flashcards"
tags: ["oc/ch16", "oc/flashcards"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 16"]]})
```

> [!tabs]
> [[16 Source Notes|Source]] [[16 Simple Notes|Simple]] [[16 Derivations|Proofs]] **Flashcards** [[16 Practice Questions|Questions]] [[16 Exam Paper|Paper]] [[16 Definitions|Defs]] [[16 Equations|Eqns]] [[15 Flashcards|◀ 15]] [[17 Flashcards|17 ▶]]

# 16 · Flashcards

> [!lede]
> 82 flashcards for chapter 16. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch16/definitions
Define: Relational database::A database that stores data in tables linked by matching key values.
Define: Primary key::An attribute, or set of attributes, that uniquely identifies each row of a table.
Define: Foreign key::An attribute in one table that is the primary key of another table and links the two.
Define: Composite key::A primary key made of two or more attributes together.
Define: Normalisation::Organising data into tables so that each fact is stored only once and dependencies are sensible.
Define: Third normal form::A design in 2NF where no non-key attribute depends on another non-key attribute.
Define: Referential integrity::The rule that every foreign key value must match an existing primary key value.
Define: Join::A query operation that combines rows from two tables where linking values match.
Define: Transaction::A group of operations that is carried out completely or not at all.
Define: ACID::Atomicity, consistency, isolation and durability: four properties that keep transactions reliable.
Define: Record locking::Preventing other users from changing a record while one user is working on it.
Define: Deadlock::A situation where two or more transactions each wait for something the other has locked, so none can continue.
Define: Index::An extra structure that lets a database find rows by an attribute quickly.
Define: SQL injection::An attack in which input is written so that the database runs it as part of a command.

## Name the term
#flashcards/oc/ch16/terms
Which term means: A database that stores data in tables linked by matching key values.::Relational database
Which term means: An attribute, or set of attributes, that uniquely identifies each row of a table.::Primary key
Which term means: An attribute in one table that is the primary key of another table and links the two.::Foreign key
Which term means: A primary key made of two or more attributes together.::Composite key
Which term means: Organising data into tables so that each fact is stored only once and dependencies are sensible.::Normalisation
Which term means: A design in 2NF where no non-key attribute depends on another non-key attribute.::Third normal form
Which term means: The rule that every foreign key value must match an existing primary key value.::Referential integrity
Which term means: A query operation that combines rows from two tables where linking values match.::Join
Which term means: A group of operations that is carried out completely or not at all.::Transaction
Which term means: Atomicity, consistency, isolation and durability: four properties that keep transactions reliable.::ACID
Which term means: Preventing other users from changing a record while one user is working on it.::Record locking
Which term means: A situation where two or more transactions each wait for something the other has locked, so none can continue.::Deadlock
Which term means: An extra structure that lets a database find rows by an attribute quickly.::Index
Which term means: An attack in which input is written so that the database runs it as part of a command.::SQL injection

## Equations
#flashcards/oc/ch16/equations
State the formula for: Size of a Cartesian product::$\lvert A \times B \rvert = \lvert A \rvert \cdot \lvert B \rvert$
In $\lvert A \times B \rvert = \lvert A \rvert \cdot \lvert B \rvert$, what does each symbol mean?::$\lvert A \rvert$ = number of rows in table A, $\lvert B \rvert$ = number of rows in table B
When do you use: Size of a Cartesian product?::Use for the number of rows from two tables with no join condition.
State the formula for: Functional dependency::$X \rightarrow Y$
In $X \rightarrow Y$, what does each symbol mean?::$X$ = an attribute or set of attributes, $Y$ = an attribute with exactly one value for each value of X
When do you use: Functional dependency?::Use when deciding which table an attribute belongs in.
State the formula for: Third normal form::$\text{key} \rightarrow A \ \text{ and no } \ B \rightarrow A \ \text{ with } B \text{ non-key}$
In $\text{key} \rightarrow A \ \text{ and no } \ B \rightarrow A \ \text{ with } B \text{ non-key}$, what does each symbol mean?::$A$ = any non-key attribute, $B$ = any other non-key attribute
When do you use: Third normal form?::Use when checking that a table in 2NF has no transitive dependency.

## Key facts
#flashcards/oc/ch16/facts
What does a primary key do?::It uniquely identifies each row in a table.
What is a foreign key?::An attribute that is the primary key of another table, used to link the two.
How do you deal with a many-to-many relationship?::Add a link table that contains a foreign key to each of the two tables.
What must be removed to go from 1NF to 2NF?::Partial dependencies: attributes that depend on only part of a composite key.
What must be removed to go from 2NF to 3NF?::Transitive dependencies: non-key attributes that depend on other non-key attributes.
Which SQL clause chooses the rows?::`WHERE`
What does ORDER BY Price DESC do?::It sorts the results by price from highest to lowest.
What does ACID stand for?::Atomicity, consistency, isolation, durability.
What is the difference between DELETE and DROP?::DELETE removes rows from a table. DROP removes the whole table.
How do you prevent SQL injection?::Use parameterised queries so that input is never treated as a command.
Name the three Vs of big data.::Volume, velocity and variety.

## Explain why
#flashcards/oc/ch16/why
Why is it bad to store the same fact in several rows?::It wastes space, and if one copy is changed but not the others, the data contradicts itself.
Why is a link table needed for a many-to-many relationship?::A single field can hold only one foreign key value. The link table has one row for each pairing, so each side can be linked to many of the other.
Why does atomicity matter when money or stock is moved?::The move needs two updates. If the system failed between them, the amount would be removed from one place and never added to the other.
Why is an index not added to every attribute?::Each index takes storage space and must be updated whenever rows are added or changed, which slows those operations.
Why is a table in 1NF with a single-attribute key already in 2NF?::Second normal form only forbids depending on part of the key. A key of one attribute has no parts.

## True or false
#flashcards/oc/ch16/truefalse
True or false: A foreign key must be unique in its table.::False. Many orders can have the same CustomerID. Only a primary key must be unique.
True or false: A table in 3NF is also in 2NF.::True. Each normal form includes the rules of the one before.
True or false: `SELECT * FROM Film` returns every column of every row.::True. The star means all columns, and there is no WHERE to limit the rows.
True or false: DELETE FROM Film removes the table itself.::False. It removes all rows, but the empty table remains. DROP TABLE removes it.
True or false: Isolation means each transaction is stored on a separate computer.::False. It means that transactions running at the same time do not affect each other.
True or false: Normalisation reduces repeated data.::True. Each fact is stored in one place.
True or false: An index makes every database operation faster.::False. It speeds up searches but slows down inserts and updates.

## Quick questions
#flashcards/oc/ch16/mcq
Enrolment(StudentID, CourseID, StudentName, Grade) has the composite key StudentID and CourseID. Why is it not in 2NF?::StudentName depends only on StudentID (Depending on part of the key is a partial dependency.)
Book(ISBN, Title, PublisherID, PublisherTown) has key ISBN. Which change puts it in 3NF?::Move PublisherTown to a table with PublisherID as its key (PublisherTown depends on PublisherID, which is not the key.)
Which query lists the names of staff paid more than 30000, highest first?::`SELECT Name FROM Staff WHERE Pay > 30000 ORDER BY Pay DESC` (The order is SELECT, FROM, WHERE, ORDER BY, and DESC means descending.)
Two tables have 40 rows and 25 rows. How many rows does a query give if the join condition is left out?::1000 (Every row is paired with every other row: $40 \times 25$.)
Which ACID property means that committed changes survive a power cut?::Durability (Committed data is written to permanent storage.)
What does `UPDATE Product SET Price = 5` do?::Sets the price of every product to 5 (With no WHERE clause, every row is changed.)
User 1 has locked record A and wants B. User 2 has locked B and wants A. What is this called?::Deadlock (Neither can continue until one gives up its lock.)
What does referential integrity prevent?::An order that refers to a customer who does not exist (Every foreign key must match an existing primary key.)

## Cause and effect
#flashcards/oc/ch16/cause
What does this lead to: The WHERE clause is left out of a DELETE?::Every row of the table is removed
What does this lead to: A customer's town is stored in each order row?::Changing the town means changing many rows
What does this lead to: The join condition is missing?::Every row is paired with every row of the other table
What does this lead to: Two transactions each wait for a record the other has locked?::Deadlock
What does this lead to: A transaction fails halfway through?::Its changes are rolled back
What does this lead to: User input is joined straight into a query string?::SQL injection becomes possible
What does this lead to: An attribute is indexed?::Searches on it are faster and inserts are slightly slower

## Common mistakes
#flashcards/oc/ch16/mistakes
What is wrong with: "A table with a single-attribute key is always in 2NF, even if it has repeating groups."::2NF needs 1NF first, so repeating groups must already have been removed.
What is wrong with: "A foreign key must have a different value in every row."::Only primary keys must be unique. Many orders can have the same customer as their foreign key.
What is wrong with: "WHERE sorts the rows."::WHERE filters the rows. ORDER BY sorts them.
What is wrong with: "A many-to-many relationship is stored by putting a list of IDs in one field."::That breaks 1NF. Use a link table with one row for each pair.
What is wrong with: "Atomicity means that data is split into the smallest parts."::That is about atomic values in 1NF. Atomicity in ACID means a transaction is all or nothing.

## Sequences
#flashcards/oc/ch16/order
Put in order: Writing a SELECT query::SELECT the columns → FROM the tables → WHERE the rows meet a condition → GROUP BY a column if totals are needed → ORDER BY the sort column
Put in order: A lost update::User 1 reads a stock level of 10 → User 2 reads the same stock level of 10 → User 1 sells 3 and writes 7 → User 2 sells 2 and writes 8 → The sale made by user 1 has been lost

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
