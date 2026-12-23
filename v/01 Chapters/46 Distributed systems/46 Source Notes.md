---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 46
page: "source"
tags: ["oc/ch46", "oc/source"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 46"]]})
```

> [!tabs]
> **Source** [[46 Simple Notes|Simple]] [[46 Derivations|Proofs]] [[46 Flashcards|Flashcards]] [[46 Practice Questions|Questions]] [[46 Exam Paper|Paper]] [[46 Definitions|Defs]] [[46 Equations|Eqns]] [[45 Source Notes|◀ 45]]

# 46 · Distributed systems

> [!lede]
> The full notes for chapter 46, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 46 · Source Notes
> Written for this site from read alongside *An Introduction to Computer Networks* (Dordal) and *Operating Systems: Three Easy Pieces* (Arpaci-Dusseau), with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 46, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 46})
```

## Contents
[[#46.1 What makes distributed systems hard|46.1]] · [[#46.2 Logical clocks|46.2]] · [[#46.3 Vector clocks|46.3]] · [[#46.4 Replication and quorums|46.4]] · [[#46.5 Consistency models and CAP|46.5]] · [[#46.6 Consensus with Raft|46.6]] · [[#46.7 Atomic commitment and Byzantine faults|46.7]]

## 46.1 What makes distributed systems hard

> [!sec]- Read 46.1
> A **distributed system** is a set of computers that communicate only by messages and work together as one service. People build them to handle more load than one machine can, to survive failures, and to put data near its users. Three facts make them harder than a multicore program:
>
> - **Partial failure**: one machine can stop while the others go on.
> - **No global clock**: each machine's clock drifts, so timestamps from two machines cannot be compared exactly.
> - **Unbounded delay**: messages can take any length of time, or be lost.
>
> Together these mean that when no reply comes, you cannot tell whether the other machine has crashed, is slow, or did the work and its reply was lost. A **timeout** is only a guess.
>
> Models of failure range from mild to severe. In **crash-stop** a machine halts and stays down. In crash-recovery it may return with whatever it had saved on disk. A **Byzantine** machine may do anything at all, including lying.
>
> If a request times out, the client usually sends it again, so the server may carry it out twice. The remedy is to make operations **idempotent**, so that doing them twice has the same effect as once, or to attach a unique request number and have the server remember which it has done.
>
> > [!example] Making a payment safe to retry
> > "Add 10 to the balance" sent twice adds 20.
> > "Request 8f3a: add 10 to the balance" sent twice adds 10, because the server finds 8f3a in its table and returns the saved result.
>
> A group of $n$ machines that each work with probability $a$, independently, is available with probability $1 - (1-a)^n$ if any one of them is enough. Two at 99% give 99.99%. In practice failures are often not independent: power, networks and software bugs are shared.


## 46.2 Logical clocks

> [!sec]- Read 46.2
> Often the exact time of an event does not matter, only the order. Lamport's **happened-before** relation, written $\to$, is defined by three rules:
>
> 1. If $a$ comes before $b$ in the same process, then $a \to b$.
> 2. If $a$ is the sending of a message and $b$ is its receipt, then $a \to b$.
> 3. If $a \to b$ and $b \to c$, then $a \to c$.
>
> If neither $a \to b$ nor $b \to a$, the events are **concurrent**. Neither could have influenced the other.
>
> A **Lamport clock** gives each event a number that fits this order. Each process keeps a counter. It adds 1 before each event and sends the value with each message. On receipt it sets its counter to the larger of its own value and the one received, plus 1.
>
> > [!example] Two processes
> > P has events: a (local), b (sends m). Q has events: c (local), d (receives m), e (local).
> > P: a = 1, b = 2, and m carries 2.
> > Q: c = 1, then d = max(1, 2) + 1 = 3, then e = 4.
>
> If $a \to b$ then $L(a) < L(b)$. The reverse fails: above, $L(c) = 1 < L(b) = 2$, but c and b are concurrent. Breaking ties by process number turns the values into a **total order** that every machine can work out in the same way, which is enough, for example, to share a lock fairly.
>
> Physical clocks are still useful. They are kept close with protocols such as **NTP**, which estimates the offset from a request and reply. If a request leaves at $t_0$ and arrives at $t_1$, and the reply leaves at $t_2$ and arrives at $t_3$, the estimated offset is $((t_1 - t_0) + (t_2 - t_3))/2$. It is exact only if the delays in the two directions are equal.


## 46.3 Vector clocks

> [!sec]- Read 46.3
> A **vector clock** captures happened-before exactly. With $n$ processes, each keeps a list of $n$ counters. Process $i$ adds 1 to entry $i$ before each event and sends its whole list with each message. On receipt it takes the larger value in every position, then adds 1 to its own entry.
>
> Compare two vectors entry by entry: $V \le W$ if every entry of $V$ is at most the matching entry of $W$. Then $a \to b$ exactly when $V(a) \le V(b)$ and $V(a) \ne V(b)$. If neither vector is at most the other, the events are concurrent.
>
> ```python
> def event(v, i):
>     return [x + (k == i) for k, x in enumerate(v)]
>
> def receive(v, msg, i):
>     return event([max(x, y) for x, y in zip(v, msg)], i)
>
> def compare(a, b):
>     if a == b:
>         return "same"
>     if all(x <= y for x, y in zip(a, b)):
>         return "before"
>     if all(x >= y for x, y in zip(a, b)):
>         return "after"
>     return "concurrent"
>
> p = event([0, 0, 0], 0)            # P sends m
> q = receive([0, 0, 0], p, 1)       # Q receives m
> r = event([0, 0, 0], 2)            # R does something alone
> print(p, q, r)                     # [1, 0, 0] [1, 1, 0] [0, 0, 1]
> print(compare(p, q), compare(q, r))   # before concurrent
> ```
>
> > [!example] Finding conflicting updates
> > Two copies of a shopping basket are changed while the network is split.
> > Copy 1 has version [3, 1] and copy 2 has version [2, 2].
> > $3 > 2$ but $1 < 2$, so neither is newer: the updates were concurrent.
> > The system must merge them, for example by taking the union, or ask the user.
> > If copy 2 had been [2, 1], copy 1 would simply have replaced it.
>
> The price is size: one counter per process in every message. That is why practical systems keep one entry per replica and not one per client.


## 46.4 Replication and quorums

> [!sec]- Read 46.4
> **Replication** keeps copies of data on several machines, for reliability and for faster reads. The difficulty is keeping the copies in agreement.
>
> In **leader-based replication** all writes go to one leader, which sends them to its followers. If the leader waits for the followers (synchronous), a confirmed write survives the loss of the leader, but one slow follower delays every write. If it does not wait (asynchronous), writes are fast, but the newest ones can be lost if the leader dies, and reads from followers may be out of date.
>
> In **quorum replication** there is no need for a leader. With $N$ copies, a write must be stored by $W$ of them and a read must ask $R$ of them. Each value has a version number, and the reader takes the newest version it sees. If
>
> $$R + W > N$$
>
> then every read set shares at least $R + W - N \ge 1$ machine with every write set, so a read meets the latest completed write. Adding $W > N/2$ makes any two write sets overlap, so two conflicting writes cannot both gather a quorum unnoticed.
>
> ```python
> from itertools import combinations
>
> def always_overlap(n, r, w):
>     nodes = range(n)
>     return all(set(a) & set(b) for a in combinations(nodes, r) for b in combinations(nodes, w))
>
> print(always_overlap(5, 3, 3), always_overlap(5, 2, 3))   # True False
> ```
>
> > [!example] Choosing a quorum for $N = 5$
> > $R = 3, W = 3$: reads and writes both survive 2 failures.
> > $R = 1, W = 5$: fast reads, but one failure stops all writes.
> > $R = 1, W = 2$: fast both ways, but $1 + 2 \le 5$, so reads may be stale.
>
> Overlap alone is not quite the strongest guarantee. While a write is in progress, one reader may see the new value and a later reader the old one, unless readers write back what they have seen.


## 46.5 Consistency models and CAP

> [!sec]- Read 46.5
> A **consistency model** is a promise about what reads may return. From strong to weak:
>
> - **Linearisability**: every operation appears to take effect at one instant between its start and its end. The system behaves like a single copy, and a read that starts after a write has finished must see it.
> - **Sequential consistency**: there is one order that respects each client's own order, but it need not match real time.
> - **Causal consistency**: operations related by happened-before are seen in that order everywhere. Concurrent ones may be seen in different orders.
> - **Eventual consistency**: if updates stop, all copies become equal at some point. Until then, reads may be stale.
>
> > [!example] A comment and its reply
> > Ann posts a comment, Bo reads it and replies.
> > Causal: nobody sees the reply without the comment.
> > Eventual: someone may see the reply first, because the two updates travelled separately.
>
> The **CAP theorem** says that when the network is split into parts that cannot communicate (a **partition**), a system cannot provide both linearisability and availability, meaning that every request to a working machine gets a proper answer. The reason is short. Suppose a client writes on one side of the split and another reads on the other side. The second side has no way to know about the write. It must either answer with old data and lose consistency, or refuse and lose availability.
>
> CAP is often misquoted as "choose two of three". Partitions are not something you choose. The real choice is what to give up while one lasts. A bank transfer service may refuse to act, while a shopping basket may accept the update and merge later. When there is no partition there is still a trade between consistency and **latency**, since strong guarantees need round trips between copies.


## 46.6 Consensus with Raft

> [!sec]- Read 46.6
> **Consensus** means getting several machines to agree on one value, even if some fail. A sequence of such decisions gives a **replicated log**: if every machine starts in the same state and applies the same commands in the same order, all stay identical. This is **state machine replication**.
>
> The FLP result says that no deterministic algorithm can guarantee consensus in a fully asynchronous system if even one machine may crash. Practical algorithms always keep safety, and make progress whenever the network behaves well enough. **Raft** is designed to be easy to follow. A cluster has $2f + 1$ servers and survives $f$ crashes, because it needs only a **majority** of $f + 1$. Time is divided into numbered **terms**, each with at most one leader.
>
> - **Election**: a follower that hears nothing from a leader for a random time becomes a candidate, starts a new term and asks for votes. Each server votes once per term. A majority wins. Random timeouts make split votes rare.
> - **Log replication**: clients send commands to the leader, which appends them to its log and sends them to the followers. Each message names the entry just before the new ones, and a follower refuses if its log does not match there. The leader then steps back until the logs agree.
> - **Commit**: an entry from the leader's current term is **committed** once a majority has stored it. It is then safe to apply and to answer the client.
> - **Safety rule**: a server refuses to vote for a candidate whose log is less up to date than its own.
>
> > [!example] Why a committed entry is never lost
> > Five servers. An entry is committed on servers 1, 2 and 3, and then leader 1 crashes.
> > A new leader needs 3 votes from servers 2, 3, 4 and 5.
> > Any 3 of these include server 2 or 3, which holds the entry.
> > That server votes only for a log at least as up to date as its own, so the winner has the entry.
>
> During a partition, the side with a majority carries on and the other side cannot commit anything. Raft therefore chooses consistency over availability.


## 46.7 Atomic commitment and Byzantine faults

> [!sec]- Read 46.7
> A transaction that touches data on several machines must commit on all of them or on none. **Two-phase commit** (2PC) uses a coordinator:
>
> 1. **Prepare**: the coordinator asks every participant whether it can commit. A participant that says yes must first save enough to disk to be able to commit later, whatever happens.
> 2. **Commit**: if all said yes, the coordinator records "commit" on disk and tells everyone. If any said no, or timed out, it tells everyone to abort.
>
> The weak point is the coordinator. A participant that has voted yes and then hears nothing is **blocked**: it cannot commit, since another may have said no, and it cannot abort, since the decision may have been to commit. It must hold its locks and wait. Running the coordinator itself as a Raft group greatly reduces the risk. Many systems avoid the problem with a **saga**: a series of local transactions, each with a compensating action that undoes its effect if a later step fails.
>
> 2PC is not the same as consensus. It needs every participant to agree, while consensus needs only a majority.
>
> If machines may lie, majorities are not enough. Tolerating $f$ Byzantine machines needs at least $3f + 1$ in total (without signatures or similar help) and quorums of $2f + 1$. Two such quorums then share at least $f + 1$ members, so at least one is honest.
>
> > [!example] How many servers?
> > To survive 2 crashes: $2 \times 2 + 1 = 5$ servers, with quorums of 3.
> > To survive 2 Byzantine faults: $3 \times 2 + 1 = 7$ servers, with quorums of 5.
>
> Inside one organisation, crash faults are usually assumed. Byzantine protocols are used where the members do not trust each other, or in some aircraft control systems.

## Key Terms

[[46 Definitions#Distributed system|distributed system]], [[46 Definitions#Partial failure|partial failure]], [[46 Definitions#Idempotent operation|idempotent operation]], [[46 Definitions#Happened-before|happened-before]], [[46 Definitions#Lamport clock|lamport clock]], [[46 Definitions#Vector clock|vector clock]], [[46 Definitions#Quorum|quorum]], [[46 Definitions#Linearisability|linearisability]], [[46 Definitions#Eventual consistency|eventual consistency]], [[46 Definitions#Partition|partition]], [[46 Definitions#CAP theorem|cap theorem]], [[46 Definitions#Consensus|consensus]], [[46 Definitions#Raft|raft]], [[46 Definitions#Two-phase commit|two-phase commit]]

## Summary

When computers cooperate over a network with no shared clock and unreliable parts, agreeing on order and on facts takes real work.

---
Worked problems are in [[46 Practice Questions]] and the chapter paper is [[46 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 46})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 46, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
