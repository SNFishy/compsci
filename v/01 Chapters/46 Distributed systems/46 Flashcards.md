---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 46
page: "flashcards"
tags: ["oc/ch46", "oc/flashcards"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 46"]]})
```

> [!tabs]
> [[46 Source Notes|Source]] [[46 Simple Notes|Simple]] [[46 Derivations|Proofs]] **Flashcards** [[46 Practice Questions|Questions]] [[46 Exam Paper|Paper]] [[46 Definitions|Defs]] [[46 Equations|Eqns]] [[45 Flashcards|◀ 45]]

# 46 · Flashcards

> [!lede]
> 86 flashcards for chapter 46. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch46/definitions
Define: Distributed system::A set of computers that communicate by messages and act together as one service.
Define: Partial failure::A situation in which some parts of a system have failed while others still work.
Define: Idempotent operation::An operation that has the same effect when done several times as when done once.
Define: Happened-before::The ordering of events given by program order, message sending and transitivity.
Define: Lamport clock::A single counter per process that gives every event a number consistent with happened-before.
Define: Vector clock::A list of counters, one per process, that shows exactly whether one event happened before another.
Define: Quorum::A set of copies large enough that it must overlap with the other quorums used.
Define: Linearisability::The guarantee that every operation appears to take effect at one instant between its start and end.
Define: Eventual consistency::The guarantee that all copies become equal if updates stop for long enough.
Define: Partition::A network failure that splits the machines into groups that cannot communicate.
Define: CAP theorem::During a partition, a system cannot be both linearisable and available.
Define: Consensus::Agreement by several machines on one value although some may fail.
Define: Raft::A consensus algorithm that elects a leader and replicates its log to a majority.
Define: Two-phase commit::A protocol that commits a transaction on all participants or on none, by a vote and then a decision.

## Name the term
#flashcards/oc/ch46/terms
Which term means: A set of computers that communicate by messages and act together as one service.::Distributed system
Which term means: A situation in which some parts of a system have failed while others still work.::Partial failure
Which term means: An operation that has the same effect when done several times as when done once.::Idempotent operation
Which term means: The ordering of events given by program order, message sending and transitivity.::Happened-before
Which term means: A single counter per process that gives every event a number consistent with happened-before.::Lamport clock
Which term means: A list of counters, one per process, that shows exactly whether one event happened before another.::Vector clock
Which term means: A set of copies large enough that it must overlap with the other quorums used.::Quorum
Which term means: The guarantee that every operation appears to take effect at one instant between its start and end.::Linearisability
Which term means: The guarantee that all copies become equal if updates stop for long enough.::Eventual consistency
Which term means: A network failure that splits the machines into groups that cannot communicate.::Partition
Which term means: During a partition, a system cannot be both linearisable and available.::CAP theorem
Which term means: Agreement by several machines on one value although some may fail.::Consensus
Which term means: A consensus algorithm that elects a leader and replicates its log to a majority.::Raft
Which term means: A protocol that commits a transaction on all participants or on none, by a vote and then a decision.::Two-phase commit

## Equations
#flashcards/oc/ch46/equations
State the formula for: Lamport clock rule on receipt::$L \leftarrow \max(L, L_m) + 1$
In $L \leftarrow \max(L, L_m) + 1$, what does each symbol mean?::$L$ = the receiver's clock, $L_m$ = the timestamp in the message
When do you use: Lamport clock rule on receipt?::Use when a message arrives. For any other event, add 1.
State the formula for: Quorum condition::$R + W > N$
In $R + W > N$, what does each symbol mean?::$N$ = number of copies, $R$ = copies read, $W$ = copies written
When do you use: Quorum condition?::Use for checking that a read must meet the latest completed write.
State the formula for: Servers needed for f faults::$N_{crash} = 2f + 1, \qquad N_{Byzantine} = 3f + 1$
In $N_{crash} = 2f + 1, \qquad N_{Byzantine} = 3f + 1$, what does each symbol mean?::$f$ = number of faulty servers to survive
When do you use: Servers needed for f faults?::Use for sizing a consensus group.
State the formula for: Availability of n replicas::$A = 1 - (1 - a)^n$
In $A = 1 - (1 - a)^n$, what does each symbol mean?::$A$ = probability that at least one works, $a$ = probability that one works, $n$ = number of replicas
When do you use: Availability of n replicas?::Use when any one replica is enough and failures are independent.
State the formula for: Clock offset estimate::$\theta = \frac{(t_1 - t_0) + (t_2 - t_3)}{2}$
In $\theta = \frac{(t_1 - t_0) + (t_2 - t_3)}{2}$, what does each symbol mean?::$t_0$ = request sent, $t_1$ = request received, $t_2$ = reply sent, $t_3$ = reply received
When do you use: Clock offset estimate?::Use for estimating how far the server's clock is ahead of the client's, assuming equal delays each way.

## Key facts
#flashcards/oc/ch46/facts
What are the three rules of happened-before?::Order within one process, sending before receiving, and transitivity.
If L(a) < L(b) with Lamport clocks, did a happen before b?::Not necessarily. They may be concurrent.
How do vector clocks show that two events are concurrent?::Each vector has at least one entry that is larger than the other's.
What does R + W > N guarantee?::Every read quorum shares at least one copy with every write quorum.
How many crashes can a 5-server Raft group survive?::Two.
Why does Raft use random election timeouts?::To make it unlikely that several servers become candidates at once and split the vote.
When is a Raft entry from the current term committed?::When a majority of servers have stored it.
What must a system give up during a partition, according to CAP?::Either linearisability or availability.
When can a 2PC participant be blocked?::After voting yes, if the coordinator fails before announcing the decision.
How many servers are needed to survive one Byzantine fault?::Four, from $3f + 1$.

## Explain why
#flashcards/oc/ch46/why
Why can a client not be sure that a server has crashed when a request times out?::The message or its reply may be delayed or lost, or the server may be slow, and all of these look the same from outside.
Why do majority quorums prevent two leaders in the same Raft term?::Each server votes once per term, and any two majorities share a server, which would have had to vote twice.
Why is an even number of servers usually a poor choice for consensus?::Four servers need a majority of three, so they survive only one crash, the same as three servers, while each write needs more copies.
Why can a participant in two-phase commit not decide alone after voting yes?::Another participant may have voted no, or the coordinator may already have decided to commit, and it cannot tell which.
Why do Lamport clocks fail to detect concurrent events?::They squeeze the history into one number, so unrelated events also get ordered values.

## True or false
#flashcards/oc/ch46/truefalse
True or false: If a happened before b, then L(a) < L(b).::True. Every rule for updating the clock keeps this true.
True or false: Vector clocks need synchronised physical clocks.::False. They only count events and use the values carried in messages.
True or false: CAP says that a system must always give up either consistency or availability.::False. The choice is forced only while there is a partition.
True or false: A 6-server Raft group survives more crashes than a 5-server group.::False. Six servers need a majority of 4, so both survive 2 crashes.
True or false: Raft chooses consistency over availability during a partition.::True. The minority side stops committing.
True or false: Eventual consistency promises that all copies are equal within one second.::False. It gives no time limit.
True or false: Two-phase commit needs yes votes from all participants.::True. One no, or a timeout, leads to an abort.

## Quick questions
#flashcards/oc/ch46/mcq
A process with Lamport clock 7 receives a message with timestamp 4. What is its clock after the receipt?::8 (max(7, 4) + 1 = 8.)
What is the relation between events with vector clocks [2, 3, 1] and [2, 1, 4]?::They are concurrent (3 > 1 but 1 < 4, so neither is at most the other.)
With N = 7 copies and W = 4, what is the smallest R that guarantees overlap?::4 (R must be more than 7 - 4 = 3.)
What does a Raft group do on the minority side of a partition?::It cannot commit new entries (Committing needs a majority.)
Which model allows a read to return an old value for a while after a write has finished?::Eventual consistency (It promises only that the copies become equal in the end.)
Which operation is idempotent?::Set the price to 20 (Doing it twice gives the same result as once.)
How many servers does a system need to survive 3 crash faults with majority quorums?::7 (2 × 3 + 1 = 7.)
What is the main weakness of two-phase commit?::Participants can be blocked if the coordinator fails (After voting yes, a participant must wait for the decision.)

## Cause and effect
#flashcards/oc/ch46/cause
What does this lead to: A reply is lost and the client sends the request again?::The operation may be carried out twice unless it is idempotent or numbered.
What does this lead to: R + W is not more than N?::A read may contact only copies that missed the latest write.
What does this lead to: Two copies are updated independently during a partition?::Their vector clocks are concurrent and the values must be merged.
What does this lead to: A Raft follower stops hearing from the leader?::It becomes a candidate after its timeout and starts an election.
What does this lead to: The coordinator crashes after participants have voted yes?::The participants are blocked and keep holding their locks.
What does this lead to: Three of five Raft servers fail?::No majority is possible, so nothing can be committed until one returns.

## Common mistakes
#flashcards/oc/ch46/mistakes
What is wrong with: "A smaller Lamport timestamp means that the event happened first."::It may be concurrent. Only the reverse is guaranteed: a cause has a smaller timestamp than its effect.
What is wrong with: "CAP means choose any two of consistency, availability and partition tolerance."::Partitions happen whether you like it or not. The choice is between consistency and availability while one lasts.
What is wrong with: "A timeout proves that the server is down."::The server may be slow, or the reply may have been lost.
What is wrong with: "More servers always make a consensus group faster."::Each write must reach a majority, so larger groups usually write more slowly. They survive more failures.
What is wrong with: "Two-phase commit is a majority vote."::It needs a yes from every participant.

## Sequences
#flashcards/oc/ch46/order
Put in order: Committing a command in Raft::The client sends a command to the leader → The leader appends it to its own log → The leader sends the new entry to the followers → A majority of servers store the entry → The leader marks the entry as committed and applies it → The leader answers the client → Followers learn that the entry is committed and apply it
Put in order: A successful two-phase commit::The coordinator asks all participants to prepare → Each participant saves its changes to disk and votes yes → The coordinator records the decision to commit on disk → The coordinator tells all participants to commit → Each participant commits, releases its locks and confirms

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
