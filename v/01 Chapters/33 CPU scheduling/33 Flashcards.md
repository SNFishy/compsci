---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 33
page: "flashcards"
tags: ["oc/ch33", "oc/flashcards"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 33"]]})
```

> [!tabs]
> [[33 Source Notes|Source]] [[33 Simple Notes|Simple]] [[33 Derivations|Proofs]] **Flashcards** [[33 Practice Questions|Questions]] [[33 Exam Paper|Paper]] [[33 Definitions|Defs]] [[33 Equations|Eqns]] [[32 Flashcards|◀ 32]] [[34 Flashcards|34 ▶]]

# 33 · Flashcards

> [!lede]
> 87 flashcards for chapter 33. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch33/definitions
Define: Turnaround time::The time from the arrival of a job to its completion.
Define: Response time::The time from the arrival of a job to the moment it first runs.
Define: Waiting time::The total time a job spends ready but not running.
Define: CPU burst::A period in which a process calculates without waiting for input or output.
Define: Pre-emptive scheduling::Scheduling in which a running process can be stopped so that another can run.
Define: First come, first served::A rule that runs jobs to completion in order of arrival.
Define: Convoy effect::The delay of many short jobs behind one long job.
Define: Shortest job first::A non-pre-emptive rule that runs the ready job with the shortest CPU burst.
Define: Shortest remaining time first::A pre-emptive rule that always runs the ready job with the least CPU time left.
Define: Round robin::A rule in which the ready processes take turns, each running for at most one time quantum.
Define: Time quantum::The longest time a process may run before the scheduler gives another process a turn.
Define: Starvation::The situation in which a process waits without limit because others are always chosen first.
Define: Ageing::Slowly raising the priority of a process that has waited for a long time.
Define: Multi-level feedback queue::A scheduler with several priority queues that moves processes between them according to their past CPU use.

## Name the term
#flashcards/oc/ch33/terms
Which term means: The time from the arrival of a job to its completion.::Turnaround time
Which term means: The time from the arrival of a job to the moment it first runs.::Response time
Which term means: The total time a job spends ready but not running.::Waiting time
Which term means: A period in which a process calculates without waiting for input or output.::CPU burst
Which term means: Scheduling in which a running process can be stopped so that another can run.::Pre-emptive scheduling
Which term means: A rule that runs jobs to completion in order of arrival.::First come, first served
Which term means: The delay of many short jobs behind one long job.::Convoy effect
Which term means: A non-pre-emptive rule that runs the ready job with the shortest CPU burst.::Shortest job first
Which term means: A pre-emptive rule that always runs the ready job with the least CPU time left.::Shortest remaining time first
Which term means: A rule in which the ready processes take turns, each running for at most one time quantum.::Round robin
Which term means: The longest time a process may run before the scheduler gives another process a turn.::Time quantum
Which term means: The situation in which a process waits without limit because others are always chosen first.::Starvation
Which term means: Slowly raising the priority of a process that has waited for a long time.::Ageing
Which term means: A scheduler with several priority queues that moves processes between them according to their past CPU use.::Multi-level feedback queue

## Equations
#flashcards/oc/ch33/equations
State the formula for: Turnaround, response and waiting time::$T_{turn}=T_{done}-T_{arr},\quad T_{resp}=T_{first}-T_{arr},\quad T_{wait}=T_{turn}-T_{burst}$
In $T_{turn}=T_{done}-T_{arr},\quad T_{resp}=T_{first}-T_{arr},\quad T_{wait}=T_{turn}-T_{burst}$, what does each symbol mean?::$T_{done}$ = completion time, $T_{arr}$ = arrival time, $T_{first}$ = time of first running, $T_{burst}$ = CPU time needed
When do you use: Turnaround, response and waiting time?::Use for one job. Average the results over all jobs to compare schedulers.
State the formula for: Exponential average of bursts::$\tau_{n+1}=\alpha\,t_n+(1-\alpha)\,\tau_n$
In $\tau_{n+1}=\alpha\,t_n+(1-\alpha)\,\tau_n$, what does each symbol mean?::$\tau_{n+1}$ = next estimate, $t_n$ = last measured burst, $\tau_n$ = last estimate, $\alpha$ = weight between 0 and 1
When do you use: Exponential average of bursts?::Use for predicting the next CPU burst in shortest job first.
State the formula for: Longest wait in round robin::$W_{max}=(n-1)\,q$
In $W_{max}=(n-1)\,q$, what does each symbol mean?::$n$ = number of ready processes, $q$ = time quantum
When do you use: Longest wait in round robin?::Use for the longest time until a process gets its next turn, ignoring context switches.
State the formula for: CPU utilisation with context switches::$U=\frac{q}{q+s}$
In $U=\frac{q}{q+s}$, what does each symbol mean?::$U$ = fraction of time spent on useful work, $q$ = time quantum, $s$ = context switch time
When do you use: CPU utilisation with context switches?::Use when every process uses its full quantum.
State the formula for: Utilisation test for earliest deadline first::$\sum_i \frac{C_i}{T_i}\le 1$
In $\sum_i \frac{C_i}{T_i}\le 1$, what does each symbol mean?::$C_i$ = CPU time per period of task $i$, $T_i$ = period of task $i$
When do you use: Utilisation test for earliest deadline first?::Use for independent periodic tasks on one core with deadlines equal to their periods.

## Key facts
#flashcards/oc/ch33/facts
What is turnaround time?::Completion time minus arrival time.
What is response time?::Time of first running minus arrival time.
What is the convoy effect?::Many short jobs waiting behind one long job.
Which rule minimises average turnaround when all jobs arrive together?::Shortest job first.
What is the difference between SJF and SRTF?::SRTF is pre-emptive, so a new job with less time left can interrupt the running job.
What happens to round robin when the quantum is very large?::It behaves like first come, first served.
What happens to round robin when the quantum is very small?::Response time is good, but context switches waste much of the CPU time.
How does a multi-level feedback queue treat a new job?::It puts it in the top queue, as if it were short.
What does the priority boost achieve?::It prevents starvation and lets jobs whose behaviour has changed move up again.
How does lottery scheduling choose a process?::It draws a random ticket, so each process runs in proportion to its number of tickets.
What is processor affinity?::Keeping a process on the core where it last ran, so that it can use the data still in that core's cache.

## Explain why
#flashcards/oc/ch33/why
Why does shortest job first give the lowest average turnaround time?::Swapping a longer job that runs directly before a shorter one saves the shorter job more time than it costs the longer job, so increasing order is best.
Why can operating systems not use shortest job first exactly?::They do not know in advance how long the next CPU burst will be. They can only estimate it from the past.
Why does a multi-level feedback queue count the total time used at a level?::Otherwise a process could give up the CPU just before its quantum ends and stay at high priority for ever.
Why is round robin bad for average turnaround time?::It stretches every job out, so jobs of similar length all finish near the end.
Why should a scheduler favour I/O-bound processes?::They need the CPU only briefly and then keep a device busy while others calculate, so both the CPU and the devices are well used.

## True or false
#flashcards/oc/ch33/truefalse
True or false: FCFS never causes starvation when all bursts are finite.::True. Every job ahead in the queue finishes at some point.
True or false: SJF and SRTF always give the same schedule.::False. They differ when a shorter job arrives while a longer one is running.
True or false: In round robin the response time can be improved by making the quantum shorter.::True. Each process gets its first turn sooner, at the price of more context switches.
True or false: Waiting time and response time are always equal.::False. They are equal only when the job is not interrupted after it starts.
True or false: A multi-level feedback queue needs to be told the length of each job.::False. It learns from how much CPU time each job has used.
True or false: With all jobs arriving at time 0, SJF has the smallest average turnaround time of all orders.::True. This is proved with an exchange argument.
True or false: A CPU-bound process gives up the CPU often to wait for a disk.::False. That describes an I/O-bound process.

## Quick questions
#flashcards/oc/ch33/mcq
Jobs of length 6, 2 and 4 arrive at time 0 in that order. What is the average turnaround time under FCFS?::8.67 (They finish at 6, 8 and 12, and 26 / 3 is about 8.67.)
The same jobs of length 6, 2 and 4 are run by SJF. What is the average turnaround time?::6.67 (They finish at 2, 6 and 12, and 20 / 3 is about 6.67.)
Which rule can cause starvation?::Shortest remaining time first (A steady flow of short jobs can keep a long job waiting for ever.)
A job arrives at 4, first runs at 7 and finishes at 20 after 8 units of CPU time. What is its waiting time?::8 (The turnaround is 16, and 16 - 8 = 8.)
Five processes share a CPU by round robin with a quantum of 10 ms. Ignoring switch time, what is the longest wait for the next turn?::40 ms (The other 4 processes each run for at most 10 ms.)
In a multi-level feedback queue, what happens to a job that uses its whole allotment at one level?::It moves down one level (It is probably CPU-bound, so its priority falls.)
Quantum 4 ms, context switch 1 ms. What fraction of CPU time is useful if every quantum is used fully?::80% (4 / (4 + 1) = 0.8.)
Which measure matters most to a person who is typing in an editor?::Response time (The user notices the delay before each key press is handled.)

## Cause and effect
#flashcards/oc/ch33/cause
What does this lead to: A long job arrives just before many short ones under FCFS?::The short jobs all wait, which is the convoy effect
What does this lead to: Short jobs keep arriving under SRTF?::A long job may starve
What does this lead to: The quantum is much longer than every burst?::Round robin behaves like FCFS
What does this lead to: The quantum is close to the context switch time?::Much of the CPU time is wasted
What does this lead to: A process blocks before its allotment is used up?::It keeps its high priority in a multi-level feedback queue
What does this lead to: A process is moved to another core?::It runs slowly at first because its data is not in that core's cache

## Common mistakes
#flashcards/oc/ch33/mistakes
What is wrong with: "Turnaround time is the time a job spends running."::It is the whole time from arrival to completion, including waiting.
What is wrong with: "Round robin is always the best scheduler because it is fair."::It is good for response time but often poor for average turnaround time.
What is wrong with: "Shortest job first stops the running job when a shorter one arrives."::SJF is non-pre-emptive. The pre-emptive version is SRTF.
What is wrong with: "Response time is measured from time 0."::It is measured from the arrival of the job.
What is wrong with: "A multi-level feedback queue gives long jobs the highest priority because they need the most time."::Long jobs sink to lower queues, so that short and interactive jobs get quick service.

## Sequences
#flashcards/oc/ch33/order
Put in order: Scheduling a round robin quantum::Take the process at the front of the ready queue → Restore its registers and start the timer → Let it run until it blocks, finishes or the timer interrupts → Add any newly arrived processes to the back of the queue → If it is not finished, put it at the back of the queue → Repeat with the next process
Put in order: A long job in a multi-level feedback queue::It enters the top queue → It uses up its allotment there → It moves down one level → It reaches the lowest queue and shares it by round robin → The priority boost returns it to the top queue

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
