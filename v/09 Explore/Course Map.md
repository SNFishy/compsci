---
cssclasses: ["oc-wide", "oc-tool", "oc-explore", "oc-site"]
tags: ["oc/explore"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] **[[Explore|Labs]]** [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Explore", "Labs"], [null, "Course Map"]]})
```

> [!subnav]
> [[Explore|Overview]] [[Sorting Lab|Sorting]] [[Logic Lab|Logic gates]] [[CPU Lab|CPU]] [[Chapter Mind Maps|Mind Maps]] **Course Map** [[Study Ambience|Ambience]]

# Course Map

> [!lede]
> How the chapters build on each other, from A-level to the third year of a degree.

## A-level (chapters 1–18)
| Chapter | In one line | Builds on |
|---|---|---|
| [[01 Source Notes\|1 · Programming fundamentals]] | Programs store data in typed variables and are built from just three structures: sequence, selection and iteration. |  |
| [[02 Source Notes\|2 · Functions, recursion and scope]] | Subroutines split a program into named parts with their own local variables, and a subroutine that calls itself can solve a problem by solving smaller copies of it. | [[01 Source Notes\|1]] |
| [[03 Source Notes\|3 · Object-oriented programming]] | Object-oriented programming models a system as objects that bundle data with the methods that work on it, with classes as the blueprints. | [[01 Source Notes\|1]], [[02 Source Notes\|2]] |
| [[04 Source Notes\|4 · Testing and software development]] | Good software comes from a planned process, from understanding the problem to testing the solution with data chosen to make it fail. | [[01 Source Notes\|1]], [[02 Source Notes\|2]] |
| [[05 Source Notes\|5 · Number systems and binary arithmetic]] | Every number in a computer is a fixed-length pattern of bits, and the format chosen decides its range, its precision and what can go wrong. | [[01 Source Notes\|1]] |
| [[06 Source Notes\|6 · Text, images and sound as data]] | Text, pictures and sound all become numbers by agreeing codes or by sampling, and the number of bits used decides both the quality and the file size. | [[05 Source Notes\|5]] |
| [[07 Source Notes\|7 · Compression, encryption and hashing]] | Compression makes data smaller, encryption makes it unreadable without a key, and hashing turns it into a short fingerprint that cannot be reversed. | [[05 Source Notes\|5]], [[06 Source Notes\|6]] |
| [[08 Source Notes\|8 · Logic gates and circuits]] | A handful of simple gates can be wired together to compute any true/false function, to add numbers and to remember a bit. | [[05 Source Notes\|5]] |
| [[09 Source Notes\|9 · Boolean algebra and Karnaugh maps]] | Boolean expressions can be simplified with a short list of laws, or by grouping 1s on a Karnaugh map, to give circuits with fewer gates. | [[08 Source Notes\|8]] |
| [[10 Source Notes\|10 · The CPU and assembly language]] | A processor repeats one simple cycle, fetching an instruction, decoding it and executing it, billions of times a second. | [[05 Source Notes\|5]], [[08 Source Notes\|8]] |
| [[11 Source Notes\|11 · Operating systems and translators]] | The operating system shares out the hardware and hides its details, while translators turn the code people write into code a processor can run. | [[10 Source Notes\|10]] |
| [[12 Source Notes\|12 · Data structures]] | The way data is arranged decides which operations are quick, so choosing the right structure is often the most important design decision. | [[01 Source Notes\|1]], [[02 Source Notes\|2]] |
| [[13 Source Notes\|13 · Searching, sorting and Big-O]] | How to find and order data, and how to measure the way an algorithm's work grows with the size of its input. | [[01 Source Notes\|1]], [[02 Source Notes\|2]], [[12 Source Notes\|12]] |
| [[14 Source Notes\|14 · Trees, graphs and pathfinding]] | How to visit every node of a tree or graph, and how Dijkstra's algorithm and A* find shortest paths. | [[02 Source Notes\|2]], [[12 Source Notes\|12]], [[13 Source Notes\|13]] |
| [[15 Source Notes\|15 · Networks and the internet]] | How data is split into packets, addressed, routed and protected as it crosses networks. | [[05 Source Notes\|5]], [[07 Source Notes\|7]] |
| [[16 Source Notes\|16 · Databases and SQL]] | How to organise data into linked tables without repeating it, and how to ask questions of it with SQL. | [[01 Source Notes\|1]], [[12 Source Notes\|12]] |
| [[17 Source Notes\|17 · Models of computation]] | Simple abstract machines and notations that show what computers can recognise, describe and calculate, and what they never can. | [[02 Source Notes\|2]], [[12 Source Notes\|12]], [[13 Source Notes\|13]] |
| [[18 Source Notes\|18 · Law, ethics and society]] | The UK laws that apply to computing, and how to argue clearly about the effects of technology on people and the planet. | [[07 Source Notes\|7]], [[15 Source Notes\|15]], [[16 Source Notes\|16]] |

## University Year 1 (chapters 19–28)
| Chapter | In one line | Builds on |
|---|---|---|
| [[19 Source Notes\|19 · Logic, sets and relations]] | The precise language of statements, collections and connections that every later proof and algorithm relies on. | [[08 Source Notes\|8]], [[09 Source Notes\|9]], [[16 Source Notes\|16]] |
| [[20 Source Notes\|20 · Proof and induction for algorithms]] | How to be certain that a statement is true for every case, and that a program is correct for every input. | [[02 Source Notes\|2]], [[13 Source Notes\|13]], [[19 Source Notes\|19]] |
| [[21 Source Notes\|21 · Counting and probability]] | How to count possibilities without listing them, and how to reason about chance in algorithms and systems. | [[19 Source Notes\|19]], [[20 Source Notes\|20]] |
| [[22 Source Notes\|22 · Asymptotic analysis and recurrences]] | Exact definitions of Big-O, Omega and Theta, and the methods for finding the cost of loops and recursive algorithms. | [[13 Source Notes\|13]], [[20 Source Notes\|20]] |
| [[23 Source Notes\|23 · Lists, amortisation and hash tables]] | How the everyday containers behind Python's list and dict are built, and why their operations are fast on average. | [[12 Source Notes\|12]], [[21 Source Notes\|21]], [[22 Source Notes\|22]] |
| [[24 Source Notes\|24 · Balanced trees and heaps]] | Search trees stay fast only if their height stays logarithmic, and heaps give the smallest item quickly by keeping a much weaker order. | [[12 Source Notes\|12]], [[14 Source Notes\|14]], [[20 Source Notes\|20]], [[22 Source Notes\|22]], [[23 Source Notes\|23]] |
| [[25 Source Notes\|25 · Sorting in depth]] | Comparison sorts cannot beat n log n in the worst case, but integer keys can be sorted in linear time by using their digits. | [[13 Source Notes\|13]], [[20 Source Notes\|20]], [[21 Source Notes\|21]], [[22 Source Notes\|22]], [[24 Source Notes\|24]] |
| [[26 Source Notes\|26 · Memory, references and pointers]] | Memory is one long numbered list of bytes, and a pointer or reference is simply a number that says where something is. | [[01 Source Notes\|1]], [[02 Source Notes\|2]], [[05 Source Notes\|5]], [[12 Source Notes\|12]] |
| [[27 Source Notes\|27 · Combinational and sequential logic]] | Circuits without memory calculate, circuits with feedback remember, and a clock lets the two work together safely. | [[05 Source Notes\|5]], [[08 Source Notes\|8]], [[09 Source Notes\|9]] |
| [[28 Source Notes\|28 · Building a CPU]] | A processor is a register file, an ALU and memory joined by multiplexers, with control signals that are worked out from the bits of each instruction. | [[05 Source Notes\|5]], [[10 Source Notes\|10]], [[26 Source Notes\|26]], [[27 Source Notes\|27]] |

## University Year 2 (chapters 29–38)
| Chapter | In one line | Builds on |
|---|---|---|
| [[29 Source Notes\|29 · Graph algorithms]] | Searching a graph in a careful order reveals its layers, cycles and components, and relaxing edges finds cheapest paths. | [[14 Source Notes\|14]], [[20 Source Notes\|20]], [[22 Source Notes\|22]], [[23 Source Notes\|23]], [[24 Source Notes\|24]] |
| [[30 Source Notes\|30 · Greedy algorithms]] | A greedy algorithm always takes the choice that looks best now, which is fast but correct only when you can prove that it never needs to change its mind. | [[07 Source Notes\|7]], [[20 Source Notes\|20]], [[22 Source Notes\|22]], [[24 Source Notes\|24]], [[29 Source Notes\|29]] |
| [[31 Source Notes\|31 · Dynamic programming]] | If a recursive solution keeps solving the same small problems, solve each one once and store the answer. | [[02 Source Notes\|2]], [[20 Source Notes\|20]], [[22 Source Notes\|22]], [[29 Source Notes\|29]], [[30 Source Notes\|30]] |
| [[32 Source Notes\|32 · Processes and system calls]] | The kernel gives each running program its own protected world, and system calls are the only way out of it. | [[11 Source Notes\|11]], [[26 Source Notes\|26]], [[28 Source Notes\|28]] |
| [[33 Source Notes\|33 · CPU scheduling]] | The scheduler decides which ready process gets the CPU next, and no single rule is best for finishing jobs quickly, answering users quickly and being fair. | [[11 Source Notes\|11]], [[24 Source Notes\|24]], [[30 Source Notes\|30]], [[32 Source Notes\|32]] |
| [[34 Source Notes\|34 · Virtual memory]] | Every address a program uses is translated by the hardware, which gives each process a private memory that can be larger than the real one. | [[05 Source Notes\|5]], [[11 Source Notes\|11]], [[26 Source Notes\|26]], [[32 Source Notes\|32]] |
| [[35 Source Notes\|35 · Concurrency and synchronisation]] | Threads that share data can interleave in any order, so programs need locks, semaphores and condition variables to stay correct. | [[11 Source Notes\|11]], [[26 Source Notes\|26]], [[32 Source Notes\|32]], [[33 Source Notes\|33]] |
| [[36 Source Notes\|36 · File systems and storage]] | A file system turns numbered disk blocks into named files, and has to do it quickly and survive crashes and failed drives. | [[11 Source Notes\|11]], [[12 Source Notes\|12]], [[32 Source Notes\|32]], [[34 Source Notes\|34]] |
| [[37 Source Notes\|37 · TCP and UDP]] | TCP builds a reliable, ordered byte stream out of an unreliable network and adjusts its speed to what the network can carry. | [[15 Source Notes\|15]], [[32 Source Notes\|32]] |
| [[38 Source Notes\|38 · Routing and the network layer]] | Routers forward each packet using the longest matching prefix in a table, and routing protocols fill that table in. | [[05 Source Notes\|5]], [[15 Source Notes\|15]], [[29 Source Notes\|29]], [[37 Source Notes\|37]] |

## University Year 3 (chapters 39–46)
| Chapter | In one line | Builds on |
|---|---|---|
| [[39 Source Notes\|39 · Network flow and matching]] | The most that can flow through a network equals the capacity of its narrowest cut, and many matching problems are flow problems in disguise. | [[14 Source Notes\|14]], [[22 Source Notes\|22]], [[29 Source Notes\|29]] |
| [[40 Source Notes\|40 · P, NP and NP-completeness]] | Some problems are easy to check but seem hard to solve, and reductions show that thousands of them stand or fall together. | [[13 Source Notes\|13]], [[17 Source Notes\|17]], [[20 Source Notes\|20]], [[22 Source Notes\|22]], [[29 Source Notes\|29]] |
| [[41 Source Notes\|41 · Automata and computability]] | Simple machines recognise simple languages, stronger machines recognise more, and some questions cannot be answered by any machine. | [[17 Source Notes\|17]], [[19 Source Notes\|19]], [[20 Source Notes\|20]] |
| [[42 Source Notes\|42 · Caches and pipelining]] | Processors are fast because they keep nearby data close at hand and work on several instructions at once. | [[05 Source Notes\|5]], [[10 Source Notes\|10]], [[28 Source Notes\|28]], [[34 Source Notes\|34]] |
| [[43 Source Notes\|43 · Multicore and parallel performance]] | More cores help only as far as the work can be split, the caches can agree and the threads can stay out of each other's way. | [[32 Source Notes\|32]], [[35 Source Notes\|35]], [[42 Source Notes\|42]] |
| [[44 Source Notes\|44 · Kernels, protection and virtualisation]] | Hardware modes let one trusted program control the machine, and the same idea, applied twice, lets a whole operating system run as a guest. | [[11 Source Notes\|11]], [[32 Source Notes\|32]], [[33 Source Notes\|33]], [[34 Source Notes\|34]] |
| [[45 Source Notes\|45 · Cryptography and network security]] | Keys, hashes and signatures let strangers talk privately over a network that anyone can listen to or tamper with. | [[07 Source Notes\|7]], [[15 Source Notes\|15]], [[20 Source Notes\|20]], [[37 Source Notes\|37]] |
| [[46 Source Notes\|46 · Distributed systems]] | When computers cooperate over a network with no shared clock and unreliable parts, agreeing on order and on facts takes real work. | [[16 Source Notes\|16]], [[35 Source Notes\|35]], [[37 Source Notes\|37]], [[43 Source Notes\|43]] |

> [!pagefoot]
> [[Explore|← Back to Labs]] [[00 Home|⌂ Home]]
