---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 16
page: "paper"
paper: "CH16"
marks: 61
type: "paper"
markscheme: "16 Mark Scheme"
chapters: [16]
tags: ["oc/paper", "oc/ch16"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 16"]]})
```

> [!tabs]
> [[16 Source Notes|Source]] [[16 Simple Notes|Simple]] [[16 Derivations|Proofs]] [[16 Flashcards|Flashcards]] [[16 Practice Questions|Questions]] **Paper** [[16 Mark Scheme|Mark scheme]] [[16 Definitions|Defs]] [[16 Equations|Eqns]] [[15 Exam Paper|◀ 15]] [[17 Exam Paper|17 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/16 Databases and SQL/16 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH16 · Chapter paper
> **Chapter 16: Databases and SQL**
> Time allowed: **1 hour** · Total: **61 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[16 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/16 Databases and SQL/16 Exam Paper.md", "code": "CH16", "mins": 60, "qs": [[1, 10], [2, 11], [3, 11], [4, 12], [5, 11], [6, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH16", "paper": "01 Chapters/16 Databases and SQL/16 Exam Paper.md", "marks": 61, "mins": 60, "chapter": 16})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH16", "where": "paper", "marks": 61, "ms": "01 Chapters/16 Databases and SQL/16 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/16 Databases and SQL/16 Exam Paper.md", "ms": "01 Chapters/16 Databases and SQL/16 Mark Scheme.md", "code": "CH16", "marks": 61})
```

<span class="xq">1</span> This question is about **joining tables**.

<span class="xp">(a)</span> Artist has 30 rows and Song has 53 rows. Each row of Song has a foreign key that matches exactly one row of Artist. How many rows does the join of the two tables on that key return? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> How many rows does this query return?
```text
Customer
CustID  Name
1       Ella
2       Hugo
3       Dev
4       Kofi

Orders
OrderID  CustID  Total
20       3       19
21       4       5
22       4       62
23       3       13
24       2       47
25       3       85
```

```sql
SELECT Name, Total FROM Customer, Orders
WHERE Customer.CustID = Orders.CustID
AND Total > 29;
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> These statements are run in order.
```text
Item
ID  Name  Stock
1   Rug   19
2   Bag   21
3   Fan   34
4   Mug   15
5   Lamp  29
```

```sql
DELETE FROM Item WHERE Stock > 21;
UPDATE Item SET Stock = Stock + 4 WHERE Stock < 24;
SELECT SUM(Stock) FROM Item;
```
What number does the last statement return? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> List the names that this query returns, in order.
```text
Member
ID  Name  Town   Age
1   Jude  York   64
2   Dev   Bath   23
3   Hugo  Leeds  38
4   Finn  Bath   18
5   Iris  Bath   43
6   Beth  York   32
```

```sql
SELECT Name FROM Member
WHERE Age < 34
ORDER BY Name;
```
<span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **changing data**.

<span class="xp">(a)</span> These statements are run in order.
```text
Item
ID  Name  Stock
1   Fan   20
2   Lamp  17
3   Rug   26
4   Bag   7
5   Cup   38
```

```sql
DELETE FROM Item WHERE Stock > 8;
UPDATE Item SET Stock = Stock + 3 WHERE Stock < 24;
SELECT SUM(Stock) FROM Item;
```
What number does the last statement return? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A stock level is 58. Gita and Hugo both read it at the same time, with no locking. Gita sells 9, Hugo sells 3, and each writes back a new level based on the value they read. Gita writes last. By how much is the stored level wrong? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Driver has 4 rows and Van has 9 rows. Each row of Van has a foreign key that matches exactly one row of Driver. How many rows does the join of the two tables on that key return? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> List the names that this query returns, in order.
```text
Member
ID  Name  Town  Age
1   Hugo  York  26
2   Dev   York  43
3   Jude  Bath  50
4   Amir  York  55
5   Ella  Bath  62
6   Gita  York  28
```

```sql
SELECT Name FROM Member
WHERE Age < 29 AND Town <> 'Bath'
ORDER BY Name;
```
<span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **SQL queries**.

<span class="xp">(a)</span> List the names that this query returns, in order.
```text
Member
ID  Name  Town   Age
1   Cara  Bath   56
2   Hugo  Leeds  35
3   Gita  York   23
4   Ella  Bath   48
5   Amir  York   29
6   Jude  Leeds  57
```

```sql
SELECT Name FROM Member
WHERE Age < 36 OR Town = 'York'
ORDER BY Age;
```
<span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> What number does this query return?
```text
Customer
CustID  Name
1       Amir
2       Dev
3       Gita
4       Iris

Orders
OrderID  CustID  Total
20       4       34
21       1       31
22       4       52
23       2       45
24       3       18
25       4       26
```

```sql
SELECT SUM(Total) FROM Customer, Orders
WHERE Customer.CustID = Orders.CustID
AND Name = 'Amir';
```
<span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A stock level is 61. Jude and Ella both read it at the same time, with no locking. Jude sells 9 and Ella sells 4. Each works out a new level from the value they read and writes it back. Jude writes last. What stock level is stored at the end? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> These statements are run in order.
```text
Item
ID  Name  Stock
1   Cup   12
2   Bag   9
3   Lamp  10
4   Mug   36
5   Pen   24
```

```sql
DELETE FROM Item WHERE Stock > 23;
UPDATE Item SET Stock = Stock + 9 WHERE Stock < 13;
SELECT SUM(Stock) FROM Item;
```
What number does the last statement return? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **SQL queries**.

<span class="xp">(a)</span> What number does this query return?
```text
Member
ID  Name  Town   Age
1   Cara  Bath   49
2   Iris  Bath   47
3   Jude  York   44
4   Amir  Leeds  46
5   Finn  Bath   43
6   Ella  Bath   51
7   Lena  Leeds  38
```

```sql
SELECT MIN(Age) FROM Member
WHERE Town = 'Leeds';
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Student has 43 rows and Course has 78 rows. How many rows does `SELECT * FROM Student, Course` return? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> List the names that this query returns, in order.
```text
Member
ID  Name  Town   Age
1   Kofi  York   42
2   Cara  Bath   22
3   Hugo  York   16
4   Gita  Leeds  49
5   Amir  Leeds  23
6   Ella  York   50
```

```sql
SELECT Name FROM Member
WHERE Town = 'Leeds'
ORDER BY Age DESC;
```
<span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> How many rows does this query return?
```text
Customer
CustID  Name
1       Hugo
2       Lena
3       Finn

Orders
OrderID  CustID  Total
20       3       68
21       1       22
22       2       76
23       1       17
24       1       67
25       3       44
```

```sql
SELECT Name, Total FROM Customer, Orders
WHERE Customer.CustID = Orders.CustID
AND Total > 35;
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> List the names that this query returns, in order.
```text
Member
ID  Name  Town   Age
1   Kofi  Leeds  54
2   Beth  Bath   23
3   Dev   York   27
4   Amir  Bath   59
5   Lena  York   60
6   Finn  Bath   17
```

```sql
SELECT Name FROM Member
WHERE Age > 43 AND Town <> 'Bath'
ORDER BY Age;
```
<span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **SQL queries**.

<span class="xp">(a)</span> What number does this query return?
```text
Member
ID  Name  Town   Age
1   Cara  Leeds  24
2   Gita  Bath   48
3   Amir  Leeds  46
4   Finn  York   32
5   Jude  Leeds  41
6   Lena  Leeds  35
7   Hugo  York   63
```

```sql
SELECT MIN(Age) FROM Member
WHERE Town <> 'Bath';
```
<span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> These statements are run in order.
```text
Item
ID  Name  Stock
1   Cup   20
2   Rug   14
3   Mug   5
4   Pen   30
5   Lamp  39
```

```sql
UPDATE Item SET Stock = Stock + 9 WHERE Stock < 19;
DELETE FROM Item WHERE Stock > 21;
SELECT SUM(Stock) FROM Item;
```
What number does the last statement return? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A stock level is 30. Hugo and Dev both read it at the same time, with no locking. Hugo sells 3, Dev sells 8, and each writes back a new level based on the value they read. Dev writes last. By how much is the stored level wrong? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> What number does this query return?
```text
Customer
CustID  Name
1       Kofi
2       Lena
3       Iris
4       Hugo

Orders
OrderID  CustID  Total
20       2       25
21       2       44
22       2       35
23       2       10
24       4       71
25       4       9
```

```sql
SELECT SUM(Total) FROM Customer, Orders
WHERE Customer.CustID = Orders.CustID
AND Name = 'Lena';
```
<span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A theatre lets many customers book seats online at the same time. Discuss the problems this could cause for its database and how they can be dealt with. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
