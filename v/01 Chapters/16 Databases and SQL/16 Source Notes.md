---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 16
page: "source"
tags: ["oc/ch16", "oc/source"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 16"]]})
```

> [!tabs]
> **Source** [[16 Simple Notes|Simple]] [[16 Derivations|Proofs]] [[16 Flashcards|Flashcards]] [[16 Practice Questions|Questions]] [[16 Exam Paper|Paper]] [[16 Definitions|Defs]] [[16 Equations|Eqns]] [[15 Source Notes|◀ 15]] [[17 Source Notes|17 ▶]]

# 16 · Databases and SQL

> [!lede]
> The full notes for chapter 16, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 16 · Source Notes
> Written for this site from the AQA and OCR A-level Computer Science specifications; read alongside *Database Design* (Watt, Eng) and Isaac Computer Science, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 16, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 16})
```

## Contents
[[#16.1 Tables, keys and relationships|16.1]] · [[#16.2 Normalisation|16.2]] · [[#16.3 SQL queries|16.3]] · [[#16.4 Joining tables|16.4]] · [[#16.5 Changing data and defining tables|16.5]] · [[#16.6 Transactions, ACID and concurrent access|16.6]] · [[#16.7 Storing and capturing data at scale|16.7]]

## 16.1 Tables, keys and relationships

> [!sec]- Read 16.1
> A **relational database** stores data in tables (relations) that are linked by shared values. An **entity** is a kind of thing we store data about, such as a customer. An **attribute** is a property of an entity, such as a surname. Each row (record or tuple) describes one instance of the entity, and each column (field) holds one attribute.
>
> | Key | Meaning |
> |---|---|
> | Primary key | an attribute that is different for every row, so it identifies one row |
> | Composite key | a primary key made of two or more attributes together |
> | Foreign key | an attribute that is the primary key of another table and links to it |
> | Secondary key | an attribute that is indexed so that searches on it are fast (OCR) |
>
> A **flat file** database keeps everything in one table. It is simple, but details are repeated, wasting space and risking contradictions.
>
> Relationships can be one-to-one, one-to-many or many-to-many. An **entity relationship diagram** shows each entity as a box and each relationship as a line, with a "crow's foot" at the "many" end. A table design is written with the primary key underlined, for example Customer(CustomerID, Surname, Town).
>
> Relational tables cannot hold a many-to-many relationship directly. It is replaced with a **link table** whose key is made from the two foreign keys. Students and Courses, for example, become Student, Course and Enrolment(StudentID, CourseID, Grade).
>
> **Referential integrity** means that every foreign key value matches an existing primary key. It stops an order from belonging to a customer who does not exist.


## 16.2 Normalisation

> [!sec]- Read 16.2
> **Normalisation** is the process of splitting data into tables so that each fact is stored only once. It removes update, insertion and deletion anomalies: having to change the same fact in many rows, being unable to store a fact until another exists, or losing one fact by deleting another.
>
> | Form | Rule |
> |---|---|
> | First (1NF) | every value is atomic, there are no repeating groups, and there is a primary key |
> | Second (2NF) | in 1NF, and no non-key attribute depends on only part of a composite key |
> | Third (3NF) | in 2NF, and no non-key attribute depends on another non-key attribute |
>
> A **partial dependency** is where a non-key attribute depends on only part of a composite key. A **transitive dependency** is where a non-key attribute depends on another non-key attribute. A useful summary of 3NF: every non-key attribute depends on the key, the whole key and nothing but the key.
>
> > [!example] Normalising an orders table
> > Start: Order(OrderID, Date, CustomerID, CustomerName, then a repeating group of ProductID, ProductName, Quantity).
> > 1NF: remove the repeating group so that each row holds one product. The key becomes OrderID with ProductID.
> > 2NF: Date, CustomerID and CustomerName depend on OrderID only. ProductName depends on ProductID only. Split into Order(OrderID, Date, CustomerID, CustomerName), Product(ProductID, ProductName) and OrderLine(OrderID, ProductID, Quantity).
> > 3NF: CustomerName depends on CustomerID, which is not the key of Order. Move it to Customer(CustomerID, CustomerName). Order keeps CustomerID as a foreign key.
> > Result: Customer, Order, Product and OrderLine.
>
> A table with a single-attribute key that is in 1NF is automatically in 2NF, because there is no part of a key to depend on. The cost of normalisation is that queries must join tables, which can be slower.


## 16.3 SQL queries

> [!sec]- Read 16.3
> **SQL** is a declarative language for defining and using databases: you say what you want, not how to find it. The main pattern is `SELECT` columns `FROM` tables `WHERE` condition `ORDER BY` column. Python includes the SQLite database, so you can try everything here.
>
> ```python
> import sqlite3
> db = sqlite3.connect(":memory:")
> db.executescript("""
> CREATE TABLE Film (FilmID INTEGER PRIMARY KEY, Title TEXT, Year INTEGER, Mins INTEGER);
> INSERT INTO Film VALUES (1, 'Harbour', 2019, 104), (2, 'Red Kite', 2021, 95),
>                         (3, 'Long Road', 2021, 131), (4, 'Paper Sun', 2023, 88);
> """)
> for row in db.execute("SELECT Title, Mins FROM Film WHERE Year >= 2020 AND Mins < 120 ORDER BY Mins DESC"):
>     print(row)
> # ('Red Kite', 95)
> # ('Paper Sun', 88)
> ```
>
> Conditions use `=`, `<>`, `<`, `>`, `AND`, `OR`, `NOT`, `BETWEEN` and `LIKE`. In standard SQL, `LIKE 'Re%'` matches text that starts with "Re", because `%` stands for any number of characters. (Some OCR questions use `*` for this.) `ORDER BY` sorts ascending unless you add `DESC`.
>
> **Aggregate functions** such as `COUNT`, `SUM`, `AVG`, `MIN` and `MAX` combine many rows into one value. `GROUP BY` gives one result for each group.
>
> > [!example] Reading a query
> > `SELECT Year, COUNT(*) FROM Film GROUP BY Year` on the table above.
> > The rows are grouped by year: 2019 has one film, 2021 has two and 2023 has one.
> > The result is three rows: (2019, 1), (2021, 2), (2023, 1).


## 16.4 Joining tables

> [!sec]- Read 16.4
> Data that has been split between tables is brought back together with a **join**, which combines rows from two tables where the linking values match. The condition normally matches a foreign key with a primary key. The two ways of writing it below give the same result.
>
> ```python
> import sqlite3
> db = sqlite3.connect(":memory:")
> db.executescript("""
> CREATE TABLE Customer (CustomerID INTEGER PRIMARY KEY, Name TEXT);
> CREATE TABLE Orders (OrderID INTEGER PRIMARY KEY, CustomerID INTEGER, Total INTEGER,
>                      FOREIGN KEY (CustomerID) REFERENCES Customer(CustomerID));
> INSERT INTO Customer VALUES (1, 'Amir'), (2, 'Beth'), (3, 'Cara');
> INSERT INTO Orders VALUES (10, 2, 40), (11, 1, 15), (12, 2, 25);
> """)
> a = "SELECT Name, Total FROM Customer, Orders WHERE Customer.CustomerID = Orders.CustomerID AND Total > 20 ORDER BY Total"
> b = "SELECT Name, Total FROM Customer JOIN Orders ON Customer.CustomerID = Orders.CustomerID WHERE Total > 20 ORDER BY Total"
> print(db.execute(a).fetchall())   # [('Beth', 25), ('Beth', 40)]
> print(db.execute(b).fetchall())   # [('Beth', 25), ('Beth', 40)]
> ```
>
> If the matching condition is left out, every row of one table is paired with every row of the other. This is a **Cartesian product**: here $3 \times 3 = 9$ rows, most of them nonsense. When two tables both have a column called `CustomerID`, write `Customer.CustomerID` to say which one you mean. An ordinary (inner) join leaves out rows with no match, so Cara, who has no orders, does not appear.


## 16.5 Changing data and defining tables

> [!sec]- Read 16.5
> The commands that change data, called the **data manipulation language**, are short, but a missing `WHERE` clause changes every row.
>
> ```sql
> CREATE TABLE Pet (
>   PetID INTEGER PRIMARY KEY,
>   Name VARCHAR(30) NOT NULL,
>   Born DATE,
>   OwnerID INTEGER,
>   FOREIGN KEY (OwnerID) REFERENCES Owner(OwnerID)
> );
> INSERT INTO Pet (PetID, Name, Born, OwnerID) VALUES (7, 'Biscuit', '2022-03-14', 2);
> UPDATE Pet SET Name = 'Biscuits' WHERE PetID = 7;
> DELETE FROM Pet WHERE PetID = 7;
> DROP TABLE Pet;
> ```
>
> `CREATE TABLE` and `DROP TABLE` belong to the **data definition language**, the commands that define the structure of the database. `DELETE` removes rows but keeps the table, while `DROP TABLE` removes the table itself. Common data types are `INTEGER`, `REAL`, `VARCHAR(n)`, `CHAR(n)`, `DATE` and `BOOLEAN`.
>
> **SQL injection** is an attack in which input typed by a user is run as part of a query. If a program builds a query by joining strings, the input `' OR '1'='1` can turn a login check into a condition that is always true. The fix is a parameterised query, which keeps data separate from commands, for example `db.execute("SELECT * FROM User WHERE Name = ?", (name,))`.
>
> **Where the boards differ:** AQA expects you to write `CREATE TABLE`, and its queries include `SELECT`, `INSERT`, `UPDATE` and `DELETE`. OCR expects you to interpret and modify SQL, including `LIKE`, `JOIN` and `DROP`.


## 16.6 Transactions, ACID and concurrent access

> [!sec]- Read 16.6
> A **transaction** is a group of database operations treated as one unit: either all of it happens or none of it does. Moving stock from one shop to another takes two updates, and doing only one of them would leave the data wrong. A transaction ends with a commit (keep the changes) or a rollback (undo them).
>
> | Property | Meaning |
> |---|---|
> | Atomicity | all of the transaction happens, or none of it |
> | Consistency | the database moves from one valid state to another, with every rule still met |
> | Isolation | transactions running at the same time do not affect each other |
> | Durability | once committed, the changes survive a crash or power cut |
>
> Problems appear when many users work at once. In a **lost update**, two users read the same record, both change their copy, and the second save overwrites the first.
>
> | Method | How it helps |
> |---|---|
> | Record locking | one user locks a record, and others cannot change it until it is released |
> | Serialisation | transactions are ordered so that the result is as if they ran one after another |
> | Timestamp ordering | each transaction has a timestamp, and reads and writes that would break the order are rejected |
> | Commitment ordering | transactions are committed in an order based on which depends on which |
>
> **Record locking** can cause **deadlock**: user 1 has locked record A and waits for B, while user 2 has locked B and waits for A. Neither can continue until the system cancels one of them.


## 16.7 Storing and capturing data at scale

> [!sec]- Read 16.7
> An **index** is an extra structure that lets the database find rows by a chosen attribute without scanning the whole table. It works like the index of a book. It speeds up searches but takes space and must be updated on each insert, so only commonly searched attributes are indexed.
>
> Data can be captured with forms, barcodes, optical mark recognition, optical character recognition, magnetic stripes, chips and sensors. It can be exchanged between systems as **CSV**, XML or JSON files, or through an electronic data interchange.
>
> **Big data** is a term for data that does not fit easily into the usual containers. It is described with volume (too large for one server), velocity (it arrives quickly) and variety (it comes in many forms, much of it unstructured). Because it does not fit neat tables and must be spread over several machines, functional programming is useful: functions with no side effects and immutable data make it safe to split the work. A **fact-based model** stores each fact with a timestamp and never overwrites it.
>
> **Where the boards differ:** big data, the fact-based model and the named methods for controlling concurrent access are in AQA. ACID, transaction processing, record locking, redundancy, indexing, and capturing and exchanging data are in OCR. Normalisation to 3NF, SQL and entity relationships are in both.

## Key Terms

[[16 Definitions#Relational database|relational database]], [[16 Definitions#Primary key|primary key]], [[16 Definitions#Foreign key|foreign key]], [[16 Definitions#Composite key|composite key]], [[16 Definitions#Normalisation|normalisation]], [[16 Definitions#Third normal form|third normal form]], [[16 Definitions#Referential integrity|referential integrity]], [[16 Definitions#Join|join]], [[16 Definitions#Transaction|transaction]], [[16 Definitions#ACID|ACID]], [[16 Definitions#Record locking|record locking]], [[16 Definitions#Deadlock|deadlock]], [[16 Definitions#Index|index]], [[16 Definitions#SQL injection|sql injection]]

## Summary

How to organise data into linked tables without repeating it, and how to ask questions of it with SQL.

---
Worked problems are in [[16 Practice Questions]] and the chapter paper is [[16 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 16})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 16, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
