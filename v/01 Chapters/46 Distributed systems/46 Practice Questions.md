---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 46
page: "questions"
tags: ["oc/ch46", "oc/questions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 46"]]})
```

> [!tabs]
> [[46 Source Notes|Source]] [[46 Simple Notes|Simple]] [[46 Derivations|Proofs]] [[46 Flashcards|Flashcards]] **Questions** [[46 Exam Paper|Paper]] [[46 Definitions|Defs]] [[46 Equations|Eqns]] [[45 Practice Questions|◀ 45]]

# 46 · Practice Questions

> [!lede]
> 29 questions for chapter 46

> [!about]- How this page works
> 16 written questions (short answers, proofs, explain-why, true or false) and 13 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 46})
```

> [!list]- Show all 29 questions as one long list (for searching or printing)
> ### Question 46-1
> State the rules for updating a Lamport clock. [3]
>
> > [!mine]- Mark scheme
> > - add 1 before each event ✓
> > - send the clock value with every message ✓
> > - on receipt, set the clock to the larger of its own value and the received value, plus 1 ✓
>
>
> ### Question 46-2
> Compare Lamport clocks and vector clocks. [3]
>
> > [!mine]- Mark scheme
> > - a Lamport clock is one number and a vector clock has one entry per process ✓
> > - both give larger values to later events that are causally related ✓
> > - only vector clocks can show that two events are concurrent ✓
>
>
> ### Question 46-3
> Explain why a read is sure to see the latest completed write when R + W > N. [3]
>
> > [!mine]- Mark scheme
> > - the write was stored by W of the N copies ✓
> > - the read asks R copies, and R + W > N means that the two sets share at least one copy ✓
> > - the reader uses version numbers to pick the newest value among the replies ✓
>
>
> ### Question 46-4
> Describe how a new leader is elected in Raft. [4]
>
> > [!mine]- Mark scheme
> > - a follower hears nothing from a leader before its random timeout ends ✓
> > - it becomes a candidate, starts a new term and votes for itself ✓
> > - it asks the other servers for votes, and each votes at most once per term for a log that is up to date ✓
> > - it becomes leader if it gets votes from a majority ✓
>
>
> ### Question 46-5
> Why can a client not be sure that a server has crashed when a request times out? [3]
>
> > [!mine]- Model answer
> > The message or its reply may be delayed or lost, or the server may be slow, and all of these look the same from outside.
>
>
> ### Question 46-6
> Why do majority quorums prevent two leaders in the same Raft term? [3]
>
> > [!mine]- Model answer
> > Each server votes once per term, and any two majorities share a server, which would have had to vote twice.
>
>
> ### Question 46-7
> Why is an even number of servers usually a poor choice for consensus? [3]
>
> > [!mine]- Model answer
> > Four servers need a majority of three, so they survive only one crash, the same as three servers, while each write needs more copies.
>
>
> ### Question 46-8
> Why can a participant in two-phase commit not decide alone after voting yes? [3]
>
> > [!mine]- Model answer
> > Another participant may have voted no, or the coordinator may already have decided to commit, and it cannot tell which.
>
>
> ### Question 46-9
> Why do Lamport clocks fail to detect concurrent events? [2]
>
> > [!mine]- Model answer
> > They squeeze the history into one number, so unrelated events also get ordered values.
>
>
> ### Question 46-10
> True or false? If a happened before b, then L(a) < L(b). Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Every rule for updating the clock keeps this true.
>
>
> ### Question 46-11
> True or false? Vector clocks need synchronised physical clocks. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** They only count events and use the values carried in messages.
>
>
> ### Question 46-12
> True or false? CAP says that a system must always give up either consistency or availability. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** The choice is forced only while there is a partition.
>
>
> ### Question 46-13
> True or false? A 6-server Raft group survives more crashes than a 5-server group. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Six servers need a majority of 4, so both survive 2 crashes.
>
>
> ### Question 46-14
> True or false? Raft chooses consistency over availability during a partition. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** The minority side stops committing.
>
>
> ### Question 46-15
> True or false? Eventual consistency promises that all copies are equal within one second. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It gives no time limit.
>
>
> ### Question 46-16
> True or false? Two-phase commit needs yes votes from all participants. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** One no, or a timeout, leads to an abort.
>
>
> ### Question 46-17
> All Lamport clocks start at 0. Every event (local, send or receive) adds 1, and a receive first takes the larger of the two values. Events in order: a: P1 does a local step; b: P2 does a local step; c: P1 does a local step; d: P3 sends m1 to P1; e: P2 sends m2 to P1; f: P1 receives m1; g: P1 receives m2. List the Lamport timestamps of the events in the order given. [4]
>
> > [!mine]- Worked answer
> > a (P1 does a local step): 1.
> > b (P2 does a local step): 1.
> > c (P1 does a local step): 2.
> > d (P3 sends m1 to P1): 1.
> > e (P2 sends m2 to P1): 2.
> > f (P1 receives m1): 3.
> > g (P1 receives m2): 4.
> > Timestamps: 1, 1, 2, 1, 2, 3, 4.
> > **Answer: $\texttt{1,\ 1,\ 2,\ 1,\ 2,\ 3,\ 4}$**
>
>
> ### Question 46-18
> Three processes keep vector clocks (P1, P2, P3), all starting at 0, 0, 0. A process adds 1 to its own entry for every event. A receive first takes the larger value in each position. Events in order: a: P1 does a local step; b: P1 sends m1 to P2; c: P2 receives m1; d: P2 sends m2 to P1; e: P1 receives m2. Give the vector timestamp of event e as three numbers separated by commas. [3]
>
> > [!mine]- Worked answer
> > a (P1 does a local step): [1, 0, 0].
> > b (P1 sends m1 to P2): [2, 0, 0].
> > c (P2 receives m1): [2, 1, 0].
> > d (P2 sends m2 to P1): [2, 2, 0].
> > e (P1 receives m2): [3, 2, 0].
> > Event e has 3, 2, 0.
> > **Answer: $\texttt{3,\ 2,\ 0}$**
>
>
> ### Question 46-19
> A store keeps 11 copies and uses R = 3 and W = 10. How many copies can fail with both reads and writes still possible? [2]
>
> > [!mine]- Worked answer
> > Reads need 3 working copies and writes need 10.
> > The larger is 10, so 11 - 10 = 1 can fail.
> > **Answer: $1$**
>
>
> ### Question 46-20
> How many servers does a consensus group need, at the least, to survive 3 Byzantine (arbitrary) faults, with no signatures? [2]
>
> > [!mine]- Worked answer
> > The rule is 3f + 1.
> > 3 × 3 + 1 = 10.
> > **Answer: $10$**
>
>
> ### Question 46-21
> Three servers each work with probability 0.98, independently. A majority is needed. What is the availability as a percentage? [3]
>
> > [!mine]- Worked answer
> > All three work: 0.941192.
> > Exactly two work: 3 × 0.98² × 0.02 = 0.057624.
> > Total: 99.8816%.
> > **Answer: $99.8816$**
>
>
> ### Question 46-22
> A Raft group has 5 servers. The leader's log ends at entry 20. The highest entry known to match on each follower is 16, 20, 17, 17. All these entries are from the leader's current term. What is the highest entry that is committed? [3]
>
> > [!mine]- Worked answer
> > Include the leader and sort: 20, 20, 17, 17, 16.
> > A majority is 3 servers, so take value number 3 in this list.
> > Entry 17 is on at least 3 servers, so the answer is 17.
> > **Answer: $17$**
>
>
> ### Question 46-23
> A client sends a request at 858 ms and gets the reply at 924 ms (client clock). The server receives the request at 939 ms and replies at 945 ms (server clock). Assuming equal delays each way, by how many ms is the server's clock ahead of the client's? [3]
>
> > [!mine]- Worked answer
> > Request: 939 - 858 = 81.
> > Reply: 945 - 924 = 21.
> > Offset: (81 + 21) / 2 = 51 ms.
> > **Answer: $51\text{ ms}$**
>
>
> ### Question 46-24
> All Lamport clocks start at 0. Every event (local, send or receive) adds 1, and a receive first takes the larger of the two values. Events in order: a: P2 sends m1 to P1; b: P1 receives m1; c: P2 sends m2 to P3; d: P2 sends m3 to P1; e: P1 receives m3; f: P2 does a local step; g: P3 sends m4 to P1. List the Lamport timestamps of the events in the order given. [4]
>
> > [!mine]- Worked answer
> > a (P2 sends m1 to P1): 1.
> > b (P1 receives m1): 2.
> > c (P2 sends m2 to P3): 2.
> > d (P2 sends m3 to P1): 3.
> > e (P1 receives m3): 4.
> > f (P2 does a local step): 4.
> > g (P3 sends m4 to P1): 1.
> > Timestamps: 1, 2, 2, 3, 4, 4, 1.
> > **Answer: $\texttt{1,\ 2,\ 2,\ 3,\ 4,\ 4,\ 1}$**
>
>
> ### Question 46-25
> Three processes keep vector clocks (P1, P2, P3), all starting at 0, 0, 0. A process adds 1 to its own entry for every event. A receive first takes the larger value in each position. Events in order: a: P1 sends m1 to P2; b: P1 sends m2 to P3; c: P3 sends m3 to P1; d: P2 receives m1; e: P3 receives m2; f: P3 sends m4 to P1; g: P2 sends m5 to P3. Give the vector timestamp of event e as three numbers separated by commas. [3]
>
> > [!mine]- Worked answer
> > a (P1 sends m1 to P2): [1, 0, 0].
> > b (P1 sends m2 to P3): [2, 0, 0].
> > c (P3 sends m3 to P1): [0, 0, 1].
> > d (P2 receives m1): [1, 1, 0].
> > e (P3 receives m2): [2, 0, 2].
> > Event e has 2, 0, 2.
> > **Answer: $\texttt{2,\ 0,\ 2}$**
>
>
> ### Question 46-26
> A store keeps 4 copies of each item, and every write goes to 3 of them. What is the smallest read quorum R that is sure to include the latest completed write? [2]
>
> > [!mine]- Worked answer
> > The condition is R + 3 > 4.
> > The smallest R is 4 - 3 + 1 = 2.
> > **Answer: $2$**
>
>
> ### Question 46-27
> A consensus group has 10 servers. What is the largest number of crash faults it can survive, using majority quorums? [2]
>
> > [!mine]- Worked answer
> > We need 10 ≥ 2f + 1.
> > f ≤ (10 - 1) / 2, rounded down: 4.
> > **Answer: $4$**
>
>
> ### Question 46-28
> Three servers each work with probability 0.9, independently. A majority is needed. What is the availability as a percentage? [3]
>
> > [!mine]- Worked answer
> > All three work: 0.729.
> > Exactly two work: 3 × 0.9² × 0.1 = 0.243.
> > Total: 97.2%.
> > **Answer: $97.2$**
>
>
> ### Question 46-29
> A Raft group has 5 servers. The leader's log ends at entry 29. The highest entry known to match on each follower is 29, 29, 27, 25. All these entries are from the leader's current term. What is the highest entry that is committed? [3]
>
> > [!mine]- Worked answer
> > Include the leader and sort: 29, 29, 29, 27, 25.
> > A majority is 3 servers, so take value number 3 in this list.
> > Entry 29 is on at least 3 servers, so the answer is 29.
> > **Answer: $29$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
