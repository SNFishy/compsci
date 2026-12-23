---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 16
page: "questions"
tags: ["oc/ch16", "oc/questions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 16"]]})
```

> [!tabs]
> [[16 Source Notes|Source]] [[16 Simple Notes|Simple]] [[16 Derivations|Proofs]] [[16 Flashcards|Flashcards]] **Questions** [[16 Exam Paper|Paper]] [[16 Definitions|Defs]] [[16 Equations|Eqns]] [[15 Practice Questions|◀ 15]] [[17 Practice Questions|17 ▶]]

# 16 · Practice Questions

> [!lede]
> 29 questions for chapter 16

> [!about]- How this page works
> 17 written questions (short answers, proofs, explain-why, true or false) and 12 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 16})
```

> [!list]- Show all 29 questions as one long list (for searching or printing)
> ### Question 16-1
> State the three conditions for a table to be in first normal form. [3]
>
> > [!mine]- Mark scheme
> > - every value is atomic ✓
> > - there are no repeating groups of attributes ✓
> > - there is a primary key ✓
>
>
> ### Question 16-2
> Explain what is meant by each part of ACID. [4]
>
> > [!mine]- Mark scheme
> > - atomicity means all of a transaction happens or none of it ✓
> > - consistency means the database always obeys its rules before and after ✓
> > - isolation means transactions at the same time do not affect each other ✓
> > - durability means committed changes are not lost ✓
>
>
> ### Question 16-3
> Describe how a lost update can happen when two users edit the same record. [3]
>
> > [!mine]- Mark scheme
> > - both users read the same original record ✓
> > - the first user saves a change ✓
> > - the second user saves their own version, which overwrites the first change ✓
>
>
> ### Question 16-4
> Compare a flat file with a relational database. [3]
>
> > [!mine]- Mark scheme
> > - a flat file stores everything in one table ✓
> > - a relational database splits data into linked tables ✓
> > - a relational database repeats less data, so it is less likely to become inconsistent ✓
>
>
> ### Question 16-5
> A table is Member(MemberID, Name, Town). Explain what `SELECT Name FROM Member WHERE Town = 'Leeds' ORDER BY Name` returns. [2]
>
> > [!mine]- Mark scheme
> > - the names of members whose town is Leeds ✓
> > - in alphabetical order of name ✓
>
>
> ### Question 16-6
> Why is it bad to store the same fact in several rows? [2]
>
> > [!mine]- Model answer
> > It wastes space, and if one copy is changed but not the others, the data contradicts itself.
>
>
> ### Question 16-7
> Why is a link table needed for a many-to-many relationship? [2]
>
> > [!mine]- Model answer
> > A single field can hold only one foreign key value. The link table has one row for each pairing, so each side can be linked to many of the other.
>
>
> ### Question 16-8
> Why does atomicity matter when money or stock is moved? [2]
>
> > [!mine]- Model answer
> > The move needs two updates. If the system failed between them, the amount would be removed from one place and never added to the other.
>
>
> ### Question 16-9
> Why is an index not added to every attribute? [2]
>
> > [!mine]- Model answer
> > Each index takes storage space and must be updated whenever rows are added or changed, which slows those operations.
>
>
> ### Question 16-10
> Why is a table in 1NF with a single-attribute key already in 2NF? [2]
>
> > [!mine]- Model answer
> > Second normal form only forbids depending on part of the key. A key of one attribute has no parts.
>
>
> ### Question 16-11
> True or false? A foreign key must be unique in its table. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Many orders can have the same CustomerID. Only a primary key must be unique.
>
>
> ### Question 16-12
> True or false? A table in 3NF is also in 2NF. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Each normal form includes the rules of the one before.
>
>
> ### Question 16-13
> True or false? `SELECT * FROM Film` returns every column of every row. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** The star means all columns, and there is no WHERE to limit the rows.
>
>
> ### Question 16-14
> True or false? DELETE FROM Film removes the table itself. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It removes all rows, but the empty table remains. DROP TABLE removes it.
>
>
> ### Question 16-15
> True or false? Isolation means each transaction is stored on a separate computer. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It means that transactions running at the same time do not affect each other.
>
>
> ### Question 16-16
> True or false? Normalisation reduces repeated data. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Each fact is stored in one place.
>
>
> ### Question 16-17
> True or false? An index makes every database operation faster. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It speeds up searches but slows down inserts and updates.
>
>
> ### Question 16-18
> List the names that this query returns, in order.
> ```text
> Member
> ID  Name  Town   Age
> 1   Ella  York   25
> 2   Lena  Bath   24
> 3   Amir  York   44
> 4   Gita  York   58
> 5   Dev   Bath   57
> 6   Kofi  Leeds  31
> ```
>
> ```sql
> SELECT Name FROM Member
> WHERE Town = 'York'
> ORDER BY Name DESC;
> ```
>  [3]
>
> > [!mine]- Worked answer
> > The WHERE clause keeps: Ella, Amir, Gita.
> > Sort by Name in descending order.
> > The result is Gita, Ella, Amir.
> > **Answer: $\texttt{Gita,\ Ella,\ Amir}$**
>
>
> ### Question 16-19
> What number does this query return?
> ```text
> Member
> ID  Name  Town   Age
> 1   Jude  Bath   16
> 2   Finn  York   42
> 3   Cara  Bath   24
> 4   Amir  York   17
> 5   Ella  Leeds  22
> 6   Kofi  Leeds  55
> 7   Gita  Bath   27
> ```
>
> ```sql
> SELECT SUM(Age) FROM Member
> WHERE Town = 'York';
> ```
>  [2]
>
> > [!mine]- Worked answer
> > Rows with Town = York have ages 42, 17.
> > SUM adds the ages.
> > The result is 59.
> > **Answer: $59$**
>
>
> ### Question 16-20
> What number does this query return?
> ```text
> Customer
> CustID  Name
> 1       Jude
> 2       Beth
> 3       Iris
> 4       Finn
>
> Orders
> OrderID  CustID  Total
> 20       3       35
> 21       1       72
> 22       4       33
> 23       2       79
> 24       2       45
> 25       2       60
> ```
>
> ```sql
> SELECT SUM(Total) FROM Customer, Orders
> WHERE Customer.CustID = Orders.CustID
> AND Name = 'Finn';
> ```
>  [3]
>
> > [!mine]- Worked answer
> > Finn has CustID 4.
> > Totals of orders with CustID 4: 33.
> > The sum is 33.
> > **Answer: $33$**
>
>
> ### Question 16-21
> Artist has 10 rows and Song has 35 rows. Each row of Song has a foreign key that matches exactly one row of Artist. How many rows does the join of the two tables on that key return? [2]
>
> > [!mine]- Worked answer
> > Each of the 35 rows of Song matches exactly one row of Artist.
> > So the join has 35 rows, one for each row of Song.
> > **Answer: $35$**
>
>
> ### Question 16-22
> These statements are run in order.
> ```text
> Item
> ID  Name  Stock
> 1   Rug   10
> 2   Lamp  38
> 3   Fan   29
> 4   Bag   4
> 5   Pen   33
> ```
>
> ```sql
> DELETE FROM Item WHERE Stock > 14;
> UPDATE Item SET Stock = Stock + 7 WHERE Stock < 23;
> SELECT SUM(Stock) FROM Item;
> ```
> What number does the last statement return? [3]
>
> > [!mine]- Worked answer
> > After `DELETE`, the stock values are 10, 4.
> > After `UPDATE`, the stock values are 17, 11.
> > The sum is 28.
> > **Answer: $28$**
>
>
> ### Question 16-23
> A stock level is 52. Dev and Ella both read it at the same time, with no locking. Dev sells 8 and Ella sells 5. Each works out a new level from the value they read and writes it back. Ella writes last. What stock level is stored at the end? [2]
>
> > [!mine]- Worked answer
> > Both users read 52.
> > Ella writes 52 - 5 = 47, which overwrites the other change.
> > The stored level is 47. The correct level would be 39.
> > **Answer: $47$**
>
>
> ### Question 16-24
> List the names that this query returns, in order.
> ```text
> Member
> ID  Name  Town   Age
> 1   Hugo  York   42
> 2   Finn  Bath   61
> 3   Amir  Bath   40
> 4   Gita  Leeds  17
> 5   Ella  Bath   19
> 6   Iris  Bath   65
> ```
>
> ```sql
> SELECT Name FROM Member
> WHERE Age < 43 AND Town <> 'Leeds'
> ORDER BY Name;
> ```
>  [3]
>
> > [!mine]- Worked answer
> > The WHERE clause keeps: Hugo, Amir, Ella.
> > Sort by Name in ascending order.
> > The result is Amir, Ella, Hugo.
> > **Answer: $\texttt{Amir,\ Ella,\ Hugo}$**
>
>
> ### Question 16-25
> What number does this query return?
> ```text
> Member
> ID  Name  Town   Age
> 1   Amir  York   67
> 2   Beth  Leeds  22
> 3   Finn  York   55
> 4   Iris  Bath   57
> 5   Cara  York   56
> 6   Ella  Leeds  40
> 7   Gita  Leeds  48
> ```
>
> ```sql
> SELECT SUM(Age) FROM Member
> WHERE Town <> 'Leeds';
> ```
>  [2]
>
> > [!mine]- Worked answer
> > Rows with Town <> Leeds have ages 67, 55, 57, 56.
> > SUM adds the ages.
> > The result is 235.
> > **Answer: $235$**
>
>
> ### Question 16-26
> How many rows does this query return?
> ```text
> Customer
> CustID  Name
> 1       Ella
> 2       Iris
> 3       Beth
>
> Orders
> OrderID  CustID  Total
> 20       3       33
> 21       1       70
> 22       2       67
> 23       3       71
> 24       3       74
> 25       1       85
> ```
>
> ```sql
> SELECT Name, Total FROM Customer, Orders
> WHERE Customer.CustID = Orders.CustID
> AND Total > 37;
> ```
>  [2]
>
> > [!mine]- Worked answer
> > Every order matches exactly one customer, so the join gives one row for each order.
> > Keep the orders with Total more than 37: 21, 22, 23, 24, 25.
> > The query returns 5 rows.
> > **Answer: $5$**
>
>
> ### Question 16-27
> Driver has 9 rows and Van has 81 rows. How many rows does `SELECT * FROM Driver, Van` return? [2]
>
> > [!mine]- Worked answer
> > There is no join condition, so every row is paired with every row of the other table.
> > 9 × 81 = 729 rows.
> > **Answer: $729$**
>
>
> ### Question 16-28
> These statements are run in order.
> ```text
> Item
> ID  Name  Stock
> 1   Cup   32
> 2   Pen   13
> 3   Rug   31
> 4   Lamp  38
> 5   Bag   8
> ```
>
> ```sql
> UPDATE Item SET Stock = Stock + 6 WHERE Stock < 9;
> DELETE FROM Item WHERE Stock > 18;
> SELECT SUM(Stock) FROM Item;
> ```
> What number does the last statement return? [3]
>
> > [!mine]- Worked answer
> > After `UPDATE`, the stock values are 32, 13, 31, 38, 14.
> > After `DELETE`, the stock values are 13, 14.
> > The sum is 27.
> > **Answer: $27$**
>
>
> ### Question 16-29
> A stock level is 34. Jude and Kofi both read it at the same time, with no locking. Jude sells 4 and Kofi sells 7. Each works out a new level from the value they read and writes it back. Jude writes last. What stock level is stored at the end? [2]
>
> > [!mine]- Worked answer
> > Both users read 34.
> > Jude writes 34 - 4 = 30, which overwrites the other change.
> > The stored level is 30. The correct level would be 23.
> > **Answer: $30$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
