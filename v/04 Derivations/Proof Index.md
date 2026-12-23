---
cssclasses: ["oc-wide", "oc-site"]
tags: ["oc/derivations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Proof Index"]]})
```

> [!subnav]
> [[Chapters|All]] [[Programming Chapters|Programming]] [[Algorithms Chapters|Algorithms]] [[Systems Chapters|Systems]] [[Networks Chapters|Networks]] [[All Definitions|Definitions]] [[All Equations|Formulae]] **Proofs**

# Proof Index

> [!lede]
> All 112 proofs and derivations, chapter by chapter. Practise them in [[Build the Proof]].

## Chapter 1 · Programming fundamentals
- [[01 Derivations#Extracting the digits of a number|Extracting the digits of a number]] → The digits are 2, 8, 5, found with a loop `while n > 0`.
- [[01 Derivations#Tracing a loop that builds a total|Tracing a loop that builds a total]] → The final value of `total` is 84.

## Chapter 2 · Functions, recursion and scope
- [[02 Derivations#Tracing a recursive function with two parameters|Tracing a recursive function with two parameters]] → The function finds $a^b$, so the result is $3^4 = 81$ using 5 calls.
- [[02 Derivations#Counting the calls of recursive Fibonacci|Counting the calls of recursive Fibonacci]] → Finding the 6th Fibonacci number, 8, takes 25 calls, and the count keeps growing exponentially.

## Chapter 3 · Object-oriented programming
- [[03 Derivations#Tracing method look-up|Tracing method look-up]] → The result is 15, not 11, because look-up always starts from the object's own class.
- [[03 Derivations#Turning a description into classes|Turning a description into classes]] → One inheritance, one composition and one aggregation relationship.

## Chapter 4 · Testing and software development
- [[04 Derivations#A trace table for a doubling loop|A trace table for a doubling loop]] → The output is 5, the smallest whole number $k$ for which $2^k \geq 20$.
- [[04 Derivations#Choosing tests to cover every branch|Choosing tests to cover every branch]] → 2 tests cover every branch, but 4 tests are needed to cover every path.

## Chapter 5 · Number systems and binary arithmetic
- [[05 Derivations#Converting 13.25 to normalised floating point|Converting 13.25 to normalised floating point]] → Mantissa `01101010`, exponent `0100`.
- [[05 Derivations#Why flipping the bits and adding 1 gives the negative|Why flipping the bits and adding 1 gives the negative]] → $-x = \bar{x} + 1$ in $n$-bit arithmetic.
- [[05 Derivations#The range of a small floating point format|The range of a small floating point format]] → Positive normalised values run from 0.03125 to 7.5.

## Chapter 6 · Text, images and sound as data
- [[06 Derivations#The storage needed for a sound recording|The storage needed for a sound recording]] → The recording needs 34.56 MB before compression.
- [[06 Derivations#Finding an ISBN-13 check digit|Finding an ISBN-13 check digit]] → The check digit is 7, and the full code is 9780306406157.

## Chapter 7 · Compression, encryption and hashing
- [[07 Derivations#Deciding whether run-length encoding helps|Deciding whether run-length encoding helps]] → RLE makes this row smaller only if it has fewer than 20 runs, which means an average run longer than 2 pixels.
- [[07 Derivations#Breaking a Caesar cipher by frequency|Breaking a Caesar cipher by frequency]] → The key is probably 5, found without trying every shift.
- [[07 Derivations#Why everybody can use one public key|Why everybody can use one public key]] → One key pair takes the place of 50 secretly shared keys.

## Chapter 8 · Logic gates and circuits
- [[08 Derivations#Building a truth table for a three-gate circuit|Building a truth table for a three-gate circuit]] → Q is 1 for the inputs 010 and 100 only.
- [[08 Derivations#Making XOR from four NAND gates|Making XOR from four NAND gates]] → $Q = A \oplus B$ from 4 NAND gates.
- [[08 Derivations#Adding 0101 and 0011 with full adders|Adding 0101 and 0011 with full adders]] → The result is $1000_2 = 8$ with no carry out.

## Chapter 9 · Boolean algebra and Karnaugh maps
- [[09 Derivations#Proving a De Morgan law from the other laws|Proving a De Morgan law from the other laws]] → $\overline{A}\,\overline{B}$ is the complement of $A + B$, which proves the law. The other law follows by duality.
- [[09 Derivations#Simplifying the majority function|Simplifying the majority function]] → $Q = AB + BC + AC$
- [[09 Derivations#Reading a Karnaugh map with a wrapped group|Reading a Karnaugh map with a wrapped group]] → $F = \overline{C} + A\overline{B}$

## Chapter 10 · The CPU and assembly language
- [[10 Derivations#Tracing a multiplication in LMC assembly|Tracing a multiplication in LMC assembly]] → `total` holds $4 \times 3 = 12$.
- [[10 Derivations#Speed-up from a pipeline|Speed-up from a pipeline]] → As $n$ grows the speed-up gets closer to $s$, but never reaches it.
- [[10 Derivations#Choosing an instruction format|Choosing an instruction format]] → 6-bit opcode, 10-bit operand, and 1024 locations with direct addressing.

## Chapter 11 · Operating systems and translators
- [[11 Derivations#Translating a logical address|Translating a logical address]] → The physical address is 4884.
- [[11 Derivations#A trace of round robin|A trace of round robin]] → Completion times are P 9, Q 5 and R 11, with a mean of $25 \div 3 = 8.33$.
- [[11 Derivations#Why shortest job first gives the lowest mean|Why shortest job first gives the lowest mean]] → The best order has no such pair, so it is shortest first.

## Chapter 12 · Data structures
- [[12 Derivations#Inserting into a linked list|Inserting into a linked list]] → Following from the start gives nodes 0, 2, 3, 1, which hold 12, 20, 27, 35.
- [[12 Derivations#Converting infix to reverse Polish|Converting infix to reverse Polish]] → `a b + c * d -`, which needs no brackets.
- [[12 Derivations#Tracing a circular queue|Tracing a circular queue]] → From the front the queue is C, D, E, held in positions 2, 3 and 0.

## Chapter 13 · Searching, sorting and Big-O
- [[13 Derivations#Why binary search needs about log n comparisons|Why binary search needs about log n comparisons]] → at most $k = \lfloor \log_2 n \rfloor + 1$ comparisons, which is $O(\log n)$
- [[13 Derivations#Counting comparisons in a bubble sort|Counting comparisons in a bubble sort]] → bubble sort is $O(n^2)$

## Chapter 14 · Trees, graphs and pathfinding
- [[14 Derivations#Tracing Dijkstra's algorithm on a small graph|Tracing Dijkstra's algorithm on a small graph]] → the shortest path from P to S is P, Q, R, S with length 6
- [[14 Derivations#Why a visited vertex in Dijkstra's algorithm is final|Why a visited vertex in Dijkstra's algorithm is final]] → every other path to $u$ has length at least $d(u)$, so $d(u)$ is the shortest distance

## Chapter 15 · Networks and the internet
- [[15 Derivations#Finding a subnet and its host range|Finding a subnet and its host range]] → $2^5 - 2 = 30$ usable hosts on the subnet 172.20.9.64/27
- [[15 Derivations#Following a web request down and up the stack|Following a web request down and up the stack]] → the web server program receives the original HTTP request

## Chapter 16 · Databases and SQL
- [[16 Derivations#Normalising a booking table to 3NF|Normalising a booking table to 3NF]] → Booking(RoomNo, Date, GuestID), Guest(GuestID, GuestName), Room(RoomNo, RoomType) and RoomType(RoomType, RoomPrice), all in 3NF
- [[16 Derivations#How a two-table query is worked out|How a two-table query is worked out]] → two rows that hold a name and a total (a real database avoids building all 9 pairs)

## Chapter 17 · Models of computation
- [[17 Derivations#Proving the halting problem is undecidable|Proving the halting problem is undecidable]] → H cannot exist, so the halting problem is undecidable
- [[17 Derivations#Building a machine that accepts multiples of 3 in binary|Building a machine that accepts multiples of 3 in binary]] → a machine with 3 states. For example 110 (6) goes R1, R0, R0 and is accepted.

## Chapter 18 · Law, ethics and society
- [[18 Derivations#Working out whether a data practice follows the principles|Working out whether a data practice follows the principles]] → a practice that respects each principle and can be shown to do so (accountability)
- [[18 Derivations#Checking an algorithm for unequal results|Checking an algorithm for unequal results]] → evidence of unequal results that needs investigation, not yet proof of unfairness

## Chapter 19 · Logic, sets and relations
- [[19 Derivations#The classes of an equivalence relation form a partition|The classes of an equivalence relation form a partition]] → two classes are either equal or have nothing in common, so they form a partition of $A$
- [[19 Derivations#The set of infinite binary sequences is uncountable|The set of infinite binary sequences is uncountable]] → no such list exists, so the set is uncountable

## Chapter 20 · Proof and induction for algorithms
- [[20 Derivations#Correctness of finding the maximum|Correctness of finding the maximum]] → $m$ is the largest of $a_0, \dots, a_{n-1}$
- [[20 Derivations#A binary tree of height h has at most $2^{h+1} - 1$ nodes|A binary tree of height h has at most $2^{h+1} - 1$ nodes]] → the bound holds for every height, so a tree with $n$ nodes has height at least $\log_2(n+1) - 1$

## Chapter 21 · Counting and probability
- [[21 Derivations#The formula for combinations|The formula for combinations]] → $\binom{n}{k} = \frac{n!}{k!(n-k)!}$
- [[21 Derivations#Expected number of trials until a success|Expected number of trials until a success]] → $E = 1/p$

## Chapter 22 · Asymptotic analysis and recurrences
- [[22 Derivations#Solving the merge sort recurrence with a tree|Solving the merge sort recurrence with a tree]] → $T(n) = cn(\log_2 n + 1) = \Theta(n \log n)$
- [[22 Derivations#Showing that $\log(n!) = \Theta(n \log n)$|Showing that $\log(n!) = \Theta(n \log n)$]] → both bounds hold, so $\log(n!) = \Theta(n \log n)$
- [[22 Derivations#Karatsuba multiplication beats the school method|Karatsuba multiplication beats the school method]] → $T(n) = \Theta(n^{\log_2 3}) \approx \Theta(n^{1.585})$

## Chapter 23 · Lists, amortisation and hash tables
- [[23 Derivations#Potential method for a doubling array|Potential method for a doubling array]] → every append has amortised cost at most 3, so n appends cost at most $3n$
- [[23 Derivations#Probes for an unsuccessful search in open addressing|Probes for an unsuccessful search in open addressing]] → the expected number is at most $\frac{1}{1-\alpha}$

## Chapter 24 · Balanced trees and heaps
- [[24 Derivations#The height of an AVL tree is O(log n)|The height of an AVL tree is O(log n)]] → $h = O(\log n)$ (a finer argument with Fibonacci numbers improves the constant 2 to about 1.44)
- [[24 Derivations#Bottom-up heap construction is linear|Bottom-up heap construction is linear]] → building the heap takes $O(n)$ time

## Chapter 25 · Sorting in depth
- [[25 Derivations#The comparison sorting lower bound|The comparison sorting lower bound]] → every comparison sort needs $\Omega(n\log n)$ comparisons in the worst case
- [[25 Derivations#The running time of merge sort|The running time of merge sort]] → $T(n)=\Theta(n\log n)$
- [[25 Derivations#Radix sort is correct|Radix sort is correct]] → after pass $d$ the keys are fully sorted

## Chapter 26 · Memory, references and pointers
- [[26 Derivations#Address formula for a row-major array|Address formula for a row-major array]] → $A(i,j)=B+(i\,C+j)\,s$
- [[26 Derivations#Working out the size of a record|Working out the size of a record]] → the record takes 24 bytes, of which 9 are padding

## Chapter 27 · Combinational and sequential logic
- [[27 Derivations#Delay of a ripple-carry adder|Delay of a ripple-carry adder]] → the final carry is ready at time $2n+1$, which is $\Theta(n)$
- [[27 Derivations#One adder for addition and subtraction|One adder for addition and subtraction]] → one XOR gate per bit and one control line turn an adder into an adder and subtractor

## Chapter 28 · Building a CPU
- [[28 Derivations#Encoding `sub x3, x1, x2` in hexadecimal|Encoding `sub x3, x1, x2` in hexadecimal]] → the instruction is 0x402081B3
- [[28 Derivations#Deriving Amdahl's law|Deriving Amdahl's law]] → $S = \dfrac{1}{(1-p)+p/s}$, which can never exceed $1/(1-p)$

## Chapter 29 · Graph algorithms
- [[29 Derivations#Correctness of the cut property|Correctness of the cut property]] → every minimum spanning tree contains $e$
- [[29 Derivations#Bellman-Ford is correct after $V-1$ rounds|Bellman-Ford is correct after $V-1$ rounds]] → after $V-1$ rounds $d[v]$ is the true shortest distance

## Chapter 30 · Greedy algorithms
- [[30 Derivations#Earliest finish time first is optimal|Earliest finish time first is optimal]] → $m=k$, so greedy accepts as many requests as possible
- [[30 Derivations#Swapping the rarest symbols downwards|Swapping the rarest symbols downwards]] → some optimal tree has the least frequent symbol at the greatest depth, and the same argument places the second least frequent as its sibling

## Chapter 31 · Dynamic programming
- [[31 Derivations#The LCS recurrence is correct when the last characters match|The LCS recurrence is correct when the last characters match]] → $L(i,j)=L(i-1,j-1)+1$
- [[31 Derivations#Tracing the knapsack table|Tracing the knapsack table]] → the best value is 7, using items A and B

## Chapter 32 · Processes and system calls
- [[32 Derivations#Counting processes after a chain of forks|Counting processes after a chain of forks]] → there are $2^n$ processes, of which $2^n-1$ are new
- [[32 Derivations#Following a read system call|Following a read system call]] → the program continues with the bytes as the result of the call

## Chapter 33 · CPU scheduling
- [[33 Derivations#Shortest job first is optimal for average turnaround|Shortest job first is optimal for average turnaround]] → running the jobs in increasing order of length minimises the average turnaround time
- [[33 Derivations#Effect of repeated estimates in the exponential average|Effect of repeated estimates in the exponential average]] → recent bursts count most, and old ones are gradually forgotten

## Chapter 34 · Virtual memory
- [[34 Derivations#Effective access time with a TLB|Effective access time with a TLB]] → $EAT = t + m + (1-h)\,m$, so the only extra costs are the TLB time and one memory read on each miss
- [[34 Derivations#Splitting a 39-bit virtual address into three levels|Splitting a 39-bit virtual address into three levels]] → the address has three 9-bit indices and a 12-bit offset

## Chapter 35 · Concurrency and synchronisation
- [[35 Derivations#Lock ordering prevents deadlock|Lock ordering prevents deadlock]] → circular wait is impossible, so there is no deadlock
- [[35 Derivations#How an update is lost|How an update is lost]] → `total` is 6 and not 7, so one update has been lost

## Chapter 36 · File systems and storage
- [[36 Derivations#Deriving the small-write rule for RAID 5|Deriving the small-write rule for RAID 5]] → $P' = P \oplus D_1 \oplus D_1'$, costing two reads and two writes for any $n$
- [[36 Derivations#Deriving write amplification|Deriving write amplification]] → $W = \dfrac{1}{1-u}$
- [[36 Derivations#Why an average rotational delay is half a revolution|Why an average rotational delay is half a revolution]] → the average delay is $30/R$ seconds

## Chapter 37 · TCP and UDP
- [[37 Derivations#Why AIMD throughput depends on the square root of the loss rate|Why AIMD throughput depends on the square root of the loss rate]] → $T \approx \dfrac{MSS}{RTT}\sqrt{\dfrac{3}{2p}}$
- [[37 Derivations#Why a Selective Repeat window is at most half the sequence space|Why a Selective Repeat window is at most half the sequence space]] → $N \le 2^{k-1}$
- [[37 Derivations#Window needed to fill a link|Window needed to fill a link]] → $W \ge R \times RTT$, the bandwidth-delay product

## Chapter 38 · Routing and the network layer
- [[38 Derivations#Why Dijkstra-based forwarding has no loops|Why Dijkstra-based forwarding has no loops]] → consistent maps with positive costs give loop-free forwarding
- [[38 Derivations#Fragmenting a 5000-byte packet for an MTU of 1000|Fragmenting a 5000-byte packet for an MTU of 1000]] → six fragments, the last with 100 bytes of data at offset 610
- [[38 Derivations#Counting to infinity on a line of three routers|Counting to infinity on a line of three routers]] → convergence takes a number of exchanges proportional to the chosen infinity, such as 16

## Chapter 39 · Network flow and matching
- [[39 Derivations#No flow exceeds a cut|No flow exceeds a cut]] → $\lvert f \rvert \le c(S,T)$ for every flow and every cut
- [[39 Derivations#No augmenting path means a matching cut|No augmenting path means a matching cut]] → $\lvert f \rvert = c(S,T)$, so $f$ is maximum and $(S,T)$ is minimum
- [[39 Derivations#Edmonds-Karp on the running example|Edmonds-Karp on the running example]] → the maximum flow is 17, with minimum cut $S = \{s, a\}$

## Chapter 40 · P, NP and NP-completeness
- [[40 Derivations#Independent set and vertex cover are complements|Independent set and vertex cover are complements]] → $G$ has an independent set of size $k$ exactly when it has a vertex cover of size $\lvert V \rvert - k$
- [[40 Derivations#3-SAT reduces to independent set|3-SAT reduces to independent set]] → $\varphi$ is satisfiable exactly when $G$ has an independent set of size $m$
- [[40 Derivations#Splitting a long clause|Splitting a long clause]] → the new clauses can be satisfied exactly when the original clause can, using $k-2 = 3$ clauses and $k-3 = 2$ new variables

## Chapter 41 · Automata and computability
- [[41 Derivations#Correctness of the subset construction|Correctness of the subset construction]] → $D$ and $N$ recognise the same language
- [[41 Derivations#Why the k-th symbol from the end needs many states|Why the k-th symbol from the end needs many states]] → any DFA for $L_k$ has at least $2^k$ states
- [[41 Derivations#Emptiness is undecidable|Emptiness is undecidable]] → no decider for emptiness exists

## Chapter 42 · Caches and pipelining
- [[42 Derivations#Pipeline speedup|Pipeline speedup]] → the ideal speedup approaches the number of stages for long programs
- [[42 Derivations#Misses when scanning an array|Misses when scanning an array]] → sequential miss rate $= e/B$, compared with 1 for a stride of a block or more
- [[42 Derivations#Two-level AMAT|Two-level AMAT]] → $AMAT = h_1 + m_1(h_2 + m_2 M)$

## Chapter 43 · Multicore and parallel performance
- [[43 Derivations#Deriving Amdahl's law|Deriving Amdahl's law]] → $S_p = \dfrac{1}{s + (1-s)/p}$, with limit $1/s$
- [[43 Derivations#Deriving Brent's bound|Deriving Brent's bound]] → $T_p \le T_1/p + T_\infty$
- [[43 Derivations#Why both registers cannot be 0 under sequential consistency|Why both registers cannot be 0 under sequential consistency]] → at least one of `r1` and `r2` is 1

## Chapter 44 · Kernels, protection and virtualisation
- [[44 Derivations#The cost of a nested page walk|The cost of a nested page walk]] → $R = (g+1)(h+1) - 1$, which is 24 when $g = h = 4$
- [[44 Derivations#Trap and emulate for one privileged instruction|Trap and emulate for one privileged instruction]] → the guest sees the effect it expects, and the hypervisor keeps control of the machine
- [[44 Derivations#No information flows down under Bell-LaPadula|No information flows down under Bell-LaPadula]] → information can move only to the same level or a higher one, assuming levels do not change

## Chapter 45 · Cryptography and network security
- [[45 Derivations#Why RSA decryption works|Why RSA decryption works]] → $c^d \bmod n = m$ (the result also holds when $m$ shares a factor with $n$, by working modulo $p$ and $q$ separately)
- [[45 Derivations#Why both sides of Diffie-Hellman agree|Why both sides of Diffie-Hellman agree]] → both hold $g^{ab} \bmod p$, and no efficient classical way to find it from the public values is known
- [[45 Derivations#The birthday bound|The birthday bound]] → a collision becomes likely after about $2^{n/2}$ tries

## Chapter 46 · Distributed systems
- [[46 Derivations#Quorums overlap|Quorums overlap]] → every read set shares at least $R + W - N \ge 1$ copy with every write set
- [[46 Derivations#Two Byzantine quorums share an honest server|Two Byzantine quorums share an honest server]] → two conflicting decisions cannot both be approved
- [[46 Derivations#Why CAP holds|Why CAP holds]] → a contradiction, so no system can be both available and linearisable during a partition

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
