---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 33
page: "questions"
tags: ["oc/ch33", "oc/questions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 33"]]})
```

> [!tabs]
> [[33 Source Notes|Source]] [[33 Simple Notes|Simple]] [[33 Derivations|Proofs]] [[33 Flashcards|Flashcards]] **Questions** [[33 Exam Paper|Paper]] [[33 Definitions|Defs]] [[33 Equations|Eqns]] [[32 Practice Questions|◀ 32]] [[34 Practice Questions|34 ▶]]

# 33 · Practice Questions

> [!lede]
> 30 questions for chapter 33

> [!about]- How this page works
> 16 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 33})
```

> [!list]- Show all 30 questions as one long list (for searching or printing)
> ### Question 33-1
> Compare first come, first served with round robin. [4]
>
> > [!mine]- Mark scheme
> > - FCFS runs each job to completion but round robin gives each job a time quantum ✓
> > - FCFS is non-pre-emptive and round robin is pre-emptive ✓
> > - Round robin gives better response time ✓
> > - FCFS has fewer context switches (and can have better turnaround for jobs of equal length) ✓
>
>
> ### Question 33-2
> Explain how the length of the time quantum affects a round robin scheduler. [3]
>
> > [!mine]- Mark scheme
> > - A long quantum makes it behave like FCFS, with poor response time ✓
> > - A short quantum improves response time ✓
> > - If it is too short, a large part of the time is lost to context switches ✓
>
>
> ### Question 33-3
> Describe the rules of a multi-level feedback queue. [5]
>
> > [!mine]- Mark scheme
> > - There are several queues with different priorities and the highest non-empty queue runs first ✓
> > - Jobs in the same queue take turns by round robin ✓
> > - A new job enters the top queue ✓
> > - A job that uses up its allotment moves down ✓
> > - All jobs are moved to the top from time to time to prevent starvation ✓
>
>
> ### Question 33-4
> State what is meant by starvation and give one way to prevent it. [2]
>
> > [!mine]- Mark scheme
> > - A process waits without limit because other processes are always chosen first ✓
> > - It can be prevented by ageing or by a regular priority boost ✓
>
>
> ### Question 33-5
> Why does shortest job first give the lowest average turnaround time? [2]
>
> > [!mine]- Model answer
> > Swapping a longer job that runs directly before a shorter one saves the shorter job more time than it costs the longer job, so increasing order is best.
>
>
> ### Question 33-6
> Why can operating systems not use shortest job first exactly? [2]
>
> > [!mine]- Model answer
> > They do not know in advance how long the next CPU burst will be. They can only estimate it from the past.
>
>
> ### Question 33-7
> Why does a multi-level feedback queue count the total time used at a level? [2]
>
> > [!mine]- Model answer
> > Otherwise a process could give up the CPU just before its quantum ends and stay at high priority for ever.
>
>
> ### Question 33-8
> Why is round robin bad for average turnaround time? [2]
>
> > [!mine]- Model answer
> > It stretches every job out, so jobs of similar length all finish near the end.
>
>
> ### Question 33-9
> Why should a scheduler favour I/O-bound processes? [3]
>
> > [!mine]- Model answer
> > They need the CPU only briefly and then keep a device busy while others calculate, so both the CPU and the devices are well used.
>
>
> ### Question 33-10
> True or false? FCFS never causes starvation when all bursts are finite. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Every job ahead in the queue finishes at some point.
>
>
> ### Question 33-11
> True or false? SJF and SRTF always give the same schedule. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** They differ when a shorter job arrives while a longer one is running.
>
>
> ### Question 33-12
> True or false? In round robin the response time can be improved by making the quantum shorter. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Each process gets its first turn sooner, at the price of more context switches.
>
>
> ### Question 33-13
> True or false? Waiting time and response time are always equal. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** They are equal only when the job is not interrupted after it starts.
>
>
> ### Question 33-14
> True or false? A multi-level feedback queue needs to be told the length of each job. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It learns from how much CPU time each job has used.
>
>
> ### Question 33-15
> True or false? With all jobs arriving at time 0, SJF has the smallest average turnaround time of all orders. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** This is proved with an exchange argument.
>
>
> ### Question 33-16
> True or false? A CPU-bound process gives up the CPU often to wait for a disk. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** That describes an I/O-bound process.
>
>
> ### Question 33-17
> These jobs arrive at the times shown: A (arrival 0, burst 9), B (arrival 2, burst 8), C (arrival 7, burst 4), D (arrival 8, burst 5). Non-pre-emptive shortest job first is used, and context switches take no time. Ties go to the job that arrived first, then to alphabetical order. What is the average waiting time? [4]
>
> > [!mine]- Worked answer
> > Timeline: A 0-9, C 9-13, D 13-18, B 18-26.
> > The waiting times are A 0, B 16, C 2, D 5.
> > The average is 23 / 4 = 5.75.
> > **Answer: $5.75$**
>
>
> ### Question 33-18
> These jobs arrive at the times shown: A (arrival 0, burst 2), B (arrival 5, burst 6), C (arrival 7, burst 3), D (arrival 8, burst 8). Shortest remaining time first (pre-emptive) is used, and context switches take no time. Ties go to the job that arrived first. What is the average turnaround time? [5]
>
> > [!mine]- Worked answer
> > Timeline: A 0-2, B 5-7, C 7-10, B 10-14, D 14-22.
> > The turnaround times are A 2, B 9, C 3, D 14.
> > The average is 28 / 4 = 7.
> > **Answer: $7$**
>
>
> ### Question 33-19
> These jobs all arrive at time 0, in the order shown: A (burst 7), B (burst 5), C (burst 1), D (burst 9). Round robin is used with a quantum of 2, and context switches take no time. What is the average response time? [5]
>
> > [!mine]- Worked answer
> > Timeline: A 0-2, B 2-4, C 4-5, D 5-7, A 7-9, B 9-11, D 11-13, A 13-15, B 15-16, D 16-18, A 18-19, D 19-21, D 21-22.
> > The response times are A 0, B 2, C 4, D 5.
> > The average is 11 / 4 = 2.75.
> > **Answer: $2.75$**
>
>
> ### Question 33-20
> A job arrives at time 8 ms, first runs at 15 ms and finishes at 26 ms. It needs 9 ms of CPU time and does no input or output. What is its turnaround time in ms? [2]
>
> > [!mine]- Worked answer
> > Use the definition of turnaround time.
> > Completion minus arrival: 26 - 8 = 18.
> > **Answer: $18$**
>
>
> ### Question 33-21
> A scheduler predicts CPU bursts with an exponential average and alpha = 0.8. The first estimate is 14 ms, and the measured bursts are then 5, 7 ms. What is the estimate for the next burst, in ms? [3]
>
> > [!mine]- Worked answer
> > Next estimate = alpha x last burst + (1 - alpha) x last estimate.
> > 0.8 x 5 + 0.2 x 14 = 6.8.
> > 0.8 x 7 + 0.2 x 6.8 = 6.96.
> > **Answer: $6.96\text{ ms}$**
>
>
> ### Question 33-22
> A round robin scheduler has a quantum of 50 ms and a context switch time of 0.2 ms. 10 CPU-bound processes always use their full quantum. What percentage of the time does the CPU do useful work? [2]
>
> > [!mine]- Worked answer
> > Each period of 50 + 0.2 = 50.2 ms has 50 ms of useful work.
> > 50 / 50.2 x 100 = 99.6 percent.
> > **Answer: $99.6\text{ percent}$**
>
>
> ### Question 33-23
> These jobs arrive at the times shown: A (arrival 0, burst 3), B (arrival 2, burst 4), C (arrival 5, burst 4), D (arrival 6, burst 8), E (arrival 7, burst 4). First come, first served is used, and context switches take no time. Ties go to the job that arrived first, then to alphabetical order. What is the average turnaround time? [4]
>
> > [!mine]- Worked answer
> > Timeline: A 0-3, B 3-7, C 7-11, D 11-19, E 19-23.
> > The turnaround times are A 3, B 5, C 6, D 13, E 16.
> > The average is 43 / 5 = 8.6.
> > **Answer: $8.6$**
>
>
> ### Question 33-24
> These jobs arrive at the times shown: A (arrival 0, burst 5), B (arrival 3, burst 4), C (arrival 6, burst 1). Shortest remaining time first (pre-emptive) is used, and context switches take no time. Ties go to the job that arrived first. What is the average turnaround time? [5]
>
> > [!mine]- Worked answer
> > Timeline: A 0-5, B 5-6, C 6-7, B 7-10.
> > The turnaround times are A 5, B 7, C 1.
> > The average is 13 / 3 = 4.333.
> > **Answer: $4.333$**
>
>
> ### Question 33-25
> These jobs arrive at the times shown: A (arrival 0, burst 3), B (arrival 2, burst 5), C (arrival 4, burst 5), D (arrival 6, burst 3). Round robin is used with a quantum of 2, and context switches take no time. A job that arrives exactly when a quantum ends joins the queue before the job that was stopped. What is the average response time? [5]
>
> > [!mine]- Worked answer
> > Timeline: A 0-2, B 2-4, A 4-5, C 5-7, B 7-9, D 9-11, C 11-13, B 13-14, D 14-15, C 15-16.
> > The response times are A 0, B 0, C 1, D 3.
> > The average is 4 / 4 = 1.
> > **Answer: $1$**
>
>
> ### Question 33-26
> A job arrives at time 17 ms, first runs at 24 ms and finishes at 32 ms. It needs 7 ms of CPU time and does no input or output. What is its response time in ms? [2]
>
> > [!mine]- Worked answer
> > Use the definition of response time.
> > First run minus arrival: 24 - 17 = 7.
> > **Answer: $7$**
>
>
> ### Question 33-27
> A scheduler predicts CPU bursts with an exponential average and alpha = 0.2. The first estimate is 18 ms, and the measured bursts are then 11, 16 ms. What is the estimate for the next burst, in ms? [3]
>
> > [!mine]- Worked answer
> > Next estimate = alpha x last burst + (1 - alpha) x last estimate.
> > 0.2 x 11 + 0.8 x 18 = 16.6.
> > 0.2 x 16 + 0.8 x 16.6 = 16.48.
> > **Answer: $16.48\text{ ms}$**
>
>
> ### Question 33-28
> 8 processes share one CPU by round robin with a quantum of 4 ms. Each switch from one process to the next takes 0.5 ms, and every process always uses its full quantum. How many milliseconds pass between the end of one turn of a process and the start of its next turn? [3]
>
> > [!mine]- Worked answer
> > The other 7 processes run for 7 x 4 = 28 ms.
> > There are 8 switches, which take 8 x 0.5 = 4 ms.
> > The total is 32 ms.
> > **Answer: $32\text{ ms}$**
>
>
> ### Question 33-29
> These jobs all arrive at time 0, in the order shown: A (burst 4), B (burst 6), C (burst 1), D (burst 3). Non-pre-emptive shortest job first is used, and context switches take no time. Ties go to the job that arrived first, then to alphabetical order. What is the average turnaround time? [4]
>
> > [!mine]- Worked answer
> > Timeline: C 0-1, D 1-4, A 4-8, B 8-14.
> > The turnaround times are A 8, B 14, C 1, D 4.
> > The average is 27 / 4 = 6.75.
> > **Answer: $6.75$**
>
>
> ### Question 33-30
> These jobs arrive at the times shown: A (arrival 0, burst 2), B (arrival 3, burst 7), C (arrival 5, burst 3). Shortest remaining time first (pre-emptive) is used, and context switches take no time. Ties go to the job that arrived first. What is the average turnaround time? [5]
>
> > [!mine]- Worked answer
> > Timeline: A 0-2, B 3-5, C 5-8, B 8-13.
> > The turnaround times are A 2, B 10, C 3.
> > The average is 15 / 3 = 5.
> > **Answer: $5$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
