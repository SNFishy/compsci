---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 46
page: "paper"
paper: "CH46"
marks: 60
type: "paper"
markscheme: "46 Mark Scheme"
chapters: [46]
tags: ["oc/paper", "oc/ch46"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 46"]]})
```

> [!tabs]
> [[46 Source Notes|Source]] [[46 Simple Notes|Simple]] [[46 Derivations|Proofs]] [[46 Flashcards|Flashcards]] [[46 Practice Questions|Questions]] **Paper** [[46 Mark Scheme|Mark scheme]] [[46 Definitions|Defs]] [[46 Equations|Eqns]] [[45 Exam Paper|◀ 45]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/46 Distributed systems/46 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH46 · Chapter paper
> **Chapter 46: Distributed systems**
> Time allowed: **1 hour** · Total: **60 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[46 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/46 Distributed systems/46 Exam Paper.md", "code": "CH46", "mins": 60, "qs": [[1, 10], [2, 11], [3, 11], [4, 11], [5, 11], [6, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH46", "paper": "01 Chapters/46 Distributed systems/46 Exam Paper.md", "marks": 60, "mins": 60, "chapter": 46})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH46", "where": "paper", "marks": 60, "ms": "01 Chapters/46 Distributed systems/46 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/46 Distributed systems/46 Exam Paper.md", "ms": "01 Chapters/46 Distributed systems/46 Mark Scheme.md", "code": "CH46", "marks": 60})
```

<span class="xq">1</span> This question is about **availability**.

<span class="xp">(a)</span> A request must pass through 5 services in turn, each available with probability 0.98, independently. What is the availability of the whole chain as a percentage? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Three processes keep vector clocks (P1, P2, P3), all starting at 0, 0, 0. A process adds 1 to its own entry for every event. A receive first takes the larger value in each position. Events in order: a: P1 sends m1 to P3; b: P1 sends m2 to P2; c: P2 receives m2; d: P3 receives m1; e: P3 sends m3 to P1. Give the vector timestamp of event d as three numbers separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A Raft group has 7 servers. The leader's log ends at entry 24. The highest entry known to match on each follower is 20, 22, 23, 22, 24, 18. All these entries are from the leader's current term. What is the highest entry that is committed? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> How many servers does a consensus group need, at the least, to survive 8 crash faults, using majority quorums? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **Raft commit**.

<span class="xp">(a)</span> A Raft group has 7 servers. The leader's log ends at entry 14. The highest entry known to match on each follower is 8, 8, 12, 9, 10, 12. All these entries are from the leader's current term. What is the highest entry that is committed? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A store keeps 4 copies of each item, and every write goes to 3 of them. What is the smallest read quorum R that is sure to include the latest completed write? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A consensus group has 15 servers. What is the largest number of crash faults it can survive, using majority quorums? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A client sends a request at 587 ms and gets the reply at 654 ms (client clock). The server receives the request at 606 ms and replies at 607 ms (server clock). What is the total network delay for the round trip, in ms, not counting the server's own time? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> Each replica works with probability 0.9, independently of the others. A service has 2 replicas and needs only one of them. What is its availability as a percentage? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **fault tolerance**.

<span class="xp">(a)</span> A consensus group has 5 servers. What is the largest number of crash faults it can survive, using majority quorums? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A request must pass through 2 services in turn, each available with probability 0.98, independently. What is the availability of the whole chain as a percentage? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A store keeps 11 copies of each item, and every write goes to 6 of them. What is the smallest read quorum R that is sure to include the latest completed write? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A Raft group has 5 servers. The leader's log ends at entry 29. The highest entry known to match on each follower is 28, 26, 28, 25. All these entries are from the leader's current term. What is the highest entry that is committed? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> A client sends a request at 407 ms and gets the reply at 448 ms (client clock). The server receives the request at 373 ms and replies at 374 ms (server clock). What is the total network delay for the round trip, in ms, not counting the server's own time? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **Raft commit**.

<span class="xp">(a)</span> A Raft group has 5 servers. The leader's log ends at entry 17. The highest entry known to match on each follower is 17, 15, 11, 16. All these entries are from the leader's current term. What is the highest entry that is committed? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A store keeps 11 copies and uses R = 11 and W = 3. At least how many copies do any read quorum and any write quorum have in common? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> How many servers does a consensus group need, at the least, to survive 8 crash faults, using majority quorums? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> All Lamport clocks start at 0. Every event (local, send or receive) adds 1, and a receive first takes the larger of the two values. Events in order: a: P3 sends m1 to P2; b: P1 sends m2 to P2; c: P2 receives m1; d: P1 sends m3 to P3; e: P3 receives m3; f: P2 receives m2. List the Lamport timestamps of the events in the order given. <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xq">5</span> This question is about **vector clocks**.

<span class="xp">(a)</span> Three processes keep vector clocks (P1, P2, P3), all starting at 0, 0, 0. A process adds 1 to its own entry for every event. A receive first takes the larger value in each position. Events in order: a: P3 sends m1 to P1; b: P2 does a local step; c: P3 does a local step; d: P3 does a local step; e: P1 receives m1; f: P2 sends m2 to P3; g: P3 receives m2. Give the vector timestamp of event g as three numbers separated by commas. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A Raft group has 5 servers. The leader's log ends at entry 25. The highest entry known to match on each follower is 25, 22, 23, 25. All these entries are from the leader's current term. What is the highest entry that is committed? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Three servers each work with probability 0.9, independently. A majority is needed. What is the availability as a percentage? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A store keeps 11 copies and uses R = 7 and W = 5. At least how many copies do any read quorum and any write quorum have in common? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A company runs one database server and wants the service to survive the loss of a whole data centre. Discuss how to replicate the data and what trade-offs it faces. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
