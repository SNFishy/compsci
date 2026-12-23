---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 33
page: "source"
tags: ["oc/ch33", "oc/source"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 33"]]})
```

> [!tabs]
> **Source** [[33 Simple Notes|Simple]] [[33 Derivations|Proofs]] [[33 Flashcards|Flashcards]] [[33 Practice Questions|Questions]] [[33 Exam Paper|Paper]] [[33 Definitions|Defs]] [[33 Equations|Eqns]] [[32 Source Notes|◀ 32]] [[34 Source Notes|34 ▶]]

# 33 · CPU scheduling

> [!lede]
> The full notes for chapter 33, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 33 · Source Notes
> Written for this site from read alongside *Operating Systems: Three Easy Pieces* (Arpaci-Dusseau), with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 33, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 33})
```

## Contents
[[#33.1 The problem and how to measure it|33.1]] · [[#33.2 First come, first served and shortest job first|33.2]] · [[#33.3 Shortest remaining time first|33.3]] · [[#33.4 Round robin|33.4]] · [[#33.5 Priorities and the multi-level feedback queue|33.5]] · [[#33.6 Fair shares, real systems and several cores|33.6]]

## 33.1 The problem and how to measure it

> [!sec]- Read 33.1
> When several processes are ready, the **scheduler** chooses which one runs next. A process alternates between a **CPU burst**, in which it calculates, and waiting for input or output. A process with short bursts is I/O-bound, and one with long bursts is CPU-bound.
>
> We compare rules with a few measures. For one job with a known arrival time:
>
> - **turnaround time** = completion time minus arrival time;
> - **response time** = time of first running minus arrival time;
> - **waiting time** = turnaround time minus burst time (for a job with one CPU burst and no input or output).
>
> Turnaround time matters for batch work, such as rendering a film. Response time matters for a person at a keyboard. Other aims are **throughput** (jobs finished per second), fairness and meeting deadlines. These aims conflict, so a policy is always a compromise.
>
> A **pre-emptive scheduler** can take the CPU away from a running process. A non-pre-emptive one waits until the process finishes its burst or blocks.
>
> > [!example] Measuring one job
> > A job arrives at time 3, first runs at time 5, is pre-empted, and finishes at time 14. It needs 6 units of CPU time.
> > Turnaround time: $14-3=11$.
> > Response time: $5-3=2$.
> > Waiting time: $11-6=5$.
>
> To keep the examples simple, we assume that jobs use only the CPU, that a context switch takes no time and that there is one core. Section 33.6 removes these limits.


## 33.2 First come, first served and shortest job first

> [!sec]- Read 33.2
> **First come, first served** (FCFS) runs jobs in order of arrival, each to completion. It is simple and nobody waits for ever, but it suffers from the **convoy effect**: one long job at the front delays many short ones behind it.
>
> **Shortest job first** (SJF) picks the ready job with the shortest burst and runs it to completion.
>
> ```python
> def run_in_order(jobs):                    # jobs: (name, burst), all arrive at 0
>     t, total = 0, 0
>     for name, burst in jobs:
>         t += burst
>         total += t                         # turnaround = completion here
>     return total / len(jobs)
>
> jobs = [("A", 24), ("B", 3), ("C", 3)]
> print(run_in_order(jobs))                              # 27.0
> print(run_in_order(sorted(jobs, key=lambda j: j[1])))  # 13.0
> ```
>
> If all the jobs arrive together, SJF gives the smallest possible average turnaround time. The proof is an exchange argument. If a longer job of length $b$ runs directly before a shorter one of length $a$, swap them. The shorter job then finishes $b$ earlier and the longer one only $a$ later, so the total falls by $b-a$. Repeating this gives increasing order.
>
> SJF has two problems. If jobs arrive at different times, a long job may already be running when short ones arrive, and the convoy is back. Also, the scheduler does not know the length of the next burst. It can only estimate it, often with an **exponential average** of earlier bursts:
> $$\tau_{n+1} = \alpha\,t_n + (1-\alpha)\,\tau_n,$$
> where $t_n$ is the last measured burst, $\tau_n$ the last estimate and $\alpha$ is between 0 and 1.


## 33.3 Shortest remaining time first

> [!sec]- Read 33.3
> **Shortest remaining time first** (SRTF) is the pre-emptive form of SJF. Whenever a job arrives or finishes, the scheduler runs the ready job with the least time left. A new short job can interrupt a long one.
>
> ```python
> def srtf(jobs):                            # name: (arrival, burst)
>     left = {n: b for n, (a, b) in jobs.items()}
>     t, done = 0, {}
>     while left:
>         ready = [n for n in left if jobs[n][0] <= t]
>         if ready:
>             n = min(ready, key=lambda n: (left[n], jobs[n][0]))
>             left[n] -= 1
>             if left[n] == 0: done[n] = t + 1; del left[n]
>         t += 1
>     return done
>
> jobs = {"A": (0, 8), "B": (1, 4), "C": (2, 9), "D": (3, 5)}
> done = srtf(jobs)
> print(done)                                               # {'B': 5, 'D': 10, 'A': 17, 'C': 26}
> print(sum(done[n] - jobs[n][0] for n in jobs) / 4)        # 13.0
> ```
>
> A runs from 0 to 1. Then B arrives with 4 units, which is less than A's remaining 7, so B runs until 5. D has 5 left, so it runs until 10. A runs until 17 and C until 26. The average turnaround is 13. Non-pre-emptive SJF on the same jobs gives 14.25.
>
> If switching is free, SRTF gives the lowest average turnaround time for any arrival times. It still needs to know the burst lengths. It can also cause **starvation**: if short jobs keep arriving, a long job may never run. The usual cure is **ageing**, which slowly raises the priority of a job that has waited for a long time.
>
> Neither SJF nor SRTF is good for response time. Three equal jobs that arrive together still run one after another, and the third user sees nothing until the first two jobs have finished.


## 33.4 Round robin

> [!sec]- Read 33.4
> **Round robin** (RR) gives each ready process a short turn called a **time quantum** (or time slice). A process that is not finished when its quantum ends goes to the back of the queue. With $n$ ready processes and quantum $q$, nobody waits longer than $(n-1)q$ for the next turn.
>
> ```python
> from collections import deque
> def round_robin(jobs, q):                  # all arrive at 0
>     queue, t, first, done = deque(jobs), 0, {}, {}
>     while queue:
>         name, left = queue.popleft()
>         first.setdefault(name, t)
>         run = min(q, left)
>         t += run
>         if left > run: queue.append((name, left - run))
>         else: done[name] = t
>     return first, done
>
> print(round_robin([("A", 5), ("B", 3), ("C", 1)], 2))
> # ({'A': 0, 'B': 2, 'C': 4}, {'C': 5, 'B': 8, 'A': 9})
> ```
>
> Round robin is fair and has good response time. Its average turnaround time is often poor, because all the jobs are stretched out. If $n$ equal jobs of length $b$ run with a very small quantum, they all finish near time $nb$, while FCFS would finish them at $b, 2b, \dots, nb$.
>
> The quantum is a compromise. If it is very long, round robin turns into FCFS. If it is very short, context switches use up the CPU. A quantum should be much longer than the switch time and longer than most interactive bursts. Typical values are a few milliseconds.
>
> When jobs arrive at different times we need a rule for ties. In this chapter a job that arrives exactly when a quantum ends joins the queue before the job that was pre-empted.


## 33.5 Priorities and the multi-level feedback queue

> [!sec]- Read 33.5
> In **priority scheduling** each process has a number and the scheduler runs the most important ready process. SJF is a special case where the priority is the burst length. Fixed priorities can starve unimportant jobs.
>
> The **multi-level feedback queue** (MLFQ) tries to get short turnaround and good response without knowing the burst lengths. It learns from past behaviour. There are several queues, each with its own priority. The rules are:
>
> 1. A job in a higher queue runs before any job in a lower queue.
> 2. Jobs in the same queue share the CPU by round robin.
> 3. A new job starts in the top queue.
> 4. When a job has used its **time allotment** at one level, it moves down one level, however many times it has given up the CPU.
> 5. After some period, all jobs are moved back to the top queue.
>
> A new job is thus treated as if it were short. If it really is short, it finishes quickly at the top. If not, it sinks and behaves like a background job. An interactive job that blocks early uses little of its allotment and stays high for a long time.
>
> Rule 4 counts the total time used. In a version that moved a job down only when it used a full quantum in one go, a program could cheat by giving up the CPU just before the end of each quantum. This is called **gaming the scheduler**. Rule 5, the **priority boost**, prevents starvation and lets a job that has become interactive rise again.
>
> > [!example] A long job in a three-level queue
> > The quanta are 1, 2 and 4, and each allotment is one quantum. Job A needs 10 units and runs alone.
> > It runs 1 unit at the top level, then 2 at the middle, then the remaining 7 at the bottom.
> > If B, which needs 1 unit, arrives at time 5, it starts in the top queue and pre-empts A.
> > B finishes at 6 with a turnaround of 1, and A finishes at 11 instead of 10.


## 33.6 Fair shares, real systems and several cores

> [!sec]- Read 33.6
> Another approach is to aim directly at fairness. In **lottery scheduling** each process holds tickets, and a random draw decides who runs next. Over time each process gets CPU time in proportion to its tickets. A process with 30 of 120 tickets expects 25% of the CPU.
>
> Linux used the **Completely Fair Scheduler** for many years. It keeps a **virtual runtime** for each process, which grows as the process runs, and faster for processes with low weight. It always picks the process with the smallest virtual runtime, kept in a red-black tree, so choosing and inserting take $O(\log n)$ time. Since version 6.6 Linux has used a related method called EEVDF, which also gives each request a virtual deadline to improve response times.
>
> Real jobs also do input and output. When a process blocks, the scheduler should run something else, so that the CPU and the disk work at the same time. Each CPU burst can then be treated as a separate short job. Favouring I/O-bound processes keeps the devices busy and costs CPU-bound ones very little.
>
> With several cores, each core usually has its own queue, which avoids fighting over one lock. Moving a process to another core loses its warm cache, so schedulers prefer **processor affinity**, keeping a process where it ran last. But queues can become uneven, so from time to time the scheduler does **load balancing** and moves some processes. The two aims pull against each other.
>
> Real-time systems have deadlines. In **earliest deadline first** the ready job with the nearest deadline runs. On one core with independent, pre-emptible periodic jobs whose deadlines equal their periods, it meets every deadline as long as the total utilisation $\sum C_i/T_i$ is at most 1.

## Key Terms

[[33 Definitions#Turnaround time|turnaround time]], [[33 Definitions#Response time|response time]], [[33 Definitions#Waiting time|waiting time]], [[33 Definitions#CPU burst|cpu burst]], [[33 Definitions#Pre-emptive scheduling|pre-emptive scheduling]], [[33 Definitions#First come, first served|first come, first served]], [[33 Definitions#Convoy effect|convoy effect]], [[33 Definitions#Shortest job first|shortest job first]], [[33 Definitions#Shortest remaining time first|shortest remaining time first]], [[33 Definitions#Round robin|round robin]], [[33 Definitions#Time quantum|time quantum]], [[33 Definitions#Starvation|starvation]], [[33 Definitions#Ageing|ageing]], [[33 Definitions#Multi-level feedback queue|multi-level feedback queue]]

## Summary

The scheduler decides which ready process gets the CPU next, and no single rule is best for finishing jobs quickly, answering users quickly and being fair.

---
Worked problems are in [[33 Practice Questions]] and the chapter paper is [[33 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 33})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 33, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
