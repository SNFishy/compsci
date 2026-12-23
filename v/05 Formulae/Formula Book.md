---
cssclasses: ["oc-wide", "oc-site", "oc-datasheet"]
tags: ["oc/datasheet"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] [[Exam Prep|Exams]] **[[Look Up|Look Up]]** [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Look Up", "Look Up"], [null, "Formula Book"]]})
```

> [!subnav]
> [[Look Up|Overview]] **Formula Book** [[Reference Tables|Tables]] [[Spec Checklist|Spec]] [[All Equations|Formulae]] [[All Definitions|Definitions]]

# Formula Book

> [!lede]
> Every formula, law and complexity result in the course, with the chapter that teaches it.

> [!about]- How this page works
> A-level Computer Science gives you no formula booklet, so treat the A-level part as a list to learn. The chapter link opens the meaning of each symbol.

## A-level
| Result | Formula | Chapter |
|---|---|---|
| Quotient and remainder | $a = (a \operatorname{DIV} b) \times b + (a \operatorname{MOD} b)$ | [[01 Equations\|1]] |
| Values in a range | $N = \left\lceil \frac{b - a}{s} \right\rceil$ | [[01 Equations\|1]] |
| Passes of nested loops | $T = r \times c$ | [[01 Equations\|1]] |
| A triangular nested loop | $\sum_{i=0}^{n-1} i = \frac{n(n-1)}{2}$ | [[01 Equations\|1]] |
| Factorial | $n! = \begin{cases} 1 & n = 0 \\ n \times (n-1)! & n > 0 \end{cases}$ | [[02 Equations\|2]] |
| Fibonacci numbers | $F(n) = F(n-1) + F(n-2), \quad F(0) = 0, \ F(1) = 1$ | [[02 Equations\|2]] |
| Calls made by simple recursion | $C = n + 1$ | [[02 Equations\|2]] |
| Composition of functions | $(g \circ f)(x) = g(f(x))$ | [[02 Equations\|2]] |
| Members of a subclass | $M_{\text{sub}} = M_{\text{super}} \cup M_{\text{new}}$ | [[03 Equations\|3]] |
| Attribute values stored | $V = n \times a$ | [[03 Equations\|3]] |
| Inheritance against composition | $\text{inheritance: } p \times q \qquad \text{composition: } p + q$ | [[03 Equations\|3]] |
| Paths through independent decisions | $P = 2^{n}$ | [[04 Equations\|4]] |
| Boundary tests for one range | $T = \{\, a-1,\ a,\ b,\ b+1 \,\}$ | [[04 Equations\|4]] |
| Test pass rate | $r = \frac{\text{tests passed}}{\text{tests run}} \times 100\%$ | [[04 Equations\|4]] |
| Range of unsigned integers | $0 \leq x \leq 2^{n} - 1$ | [[05 Equations\|5]] |
| Range of two's complement integers | $-2^{n-1} \leq x \leq 2^{n-1} - 1$ | [[05 Equations\|5]] |
| Value of a floating point number | $N = m \times 2^{e}$ | [[05 Equations\|5]] |
| Largest positive floating point number | $N_{\max} = \left(1 - 2^{-(p-1)}\right) \times 2^{\,2^{q-1} - 1}$ | [[05 Equations\|5]] |
| Absolute and relative error | $E_{\text{abs}} = \lvert x - x' \rvert \qquad E_{\text{rel}} = \frac{\lvert x - x' \rvert}{\lvert x \rvert}$ | [[05 Equations\|5]] |
| Size of a bitmap | $S = w \times h \times d$ | [[06 Equations\|6]] |
| Number of colours | $C = 2^{d}$ | [[06 Equations\|6]] |
| Size of a sound recording | $S = f \times b \times t \times c$ | [[06 Equations\|6]] |
| Nyquist's theorem | $f_s \geq 2 f_{\max}$ | [[06 Equations\|6]] |
| Compression ratio | $R = \frac{S_{\text{original}}}{S_{\text{compressed}}}$ | [[07 Equations\|7]] |
| Size after run-length encoding | $S = r(c + d)$ | [[07 Equations\|7]] |
| Caesar cipher | $C = (P + k) \bmod 26 \qquad P = (C - k) \bmod 26$ | [[07 Equations\|7]] |
| XOR undoes itself | $(P \oplus K) \oplus K = P$ | [[07 Equations\|7]] |
| Keys needed for n people | $N_{\text{sym}} = \frac{n(n-1)}{2} \qquad N_{\text{asym}} = 2n$ | [[07 Equations\|7]] |
| Half adder | $S = A \oplus B \qquad C = A \cdot B$ | [[08 Equations\|8]] |
| Full adder | $S = A \oplus B \oplus C_{in} \qquad C_{out} = A \cdot B + C_{in} \cdot (A \oplus B)$ | [[08 Equations\|8]] |
| Rows and functions | $\text{rows} = 2^{n} \qquad \text{functions} = 2^{2^{n}}$ | [[08 Equations\|8]] |
| OR from NAND gates | $A + B = \overline{\overline{A} \cdot \overline{B}}$ | [[08 Equations\|8]] |
| De Morgan's laws | $\overline{A + B} = \overline{A} \cdot \overline{B} \qquad \overline{A \cdot B} = \overline{A} + \overline{B}$ | [[09 Equations\|9]] |
| Absorption | $A + A \cdot B = A \qquad A \cdot (A + B) = A$ | [[09 Equations\|9]] |
| Removing an extra complement | $A + \overline{A} \cdot B = A + B$ | [[09 Equations\|9]] |
| Exclusive OR | $A \oplus B = A \cdot \overline{B} + \overline{A} \cdot B$ | [[09 Equations\|9]] |
| Size of a Karnaugh group | $v = n - k$ | [[09 Equations\|9]] |
| Addressable locations | $N = 2^{a}$ | [[10 Equations\|10]] |
| Number of opcodes | $I = 2^{k}$ | [[10 Equations\|10]] |
| Cycles without and with a pipeline | $T_{\text{plain}} = n s \qquad T_{\text{pipe}} = s + (n - 1)$ | [[10 Equations\|10]] |
| Time for a program | $t = \frac{n \times c}{f}$ | [[10 Equations\|10]] |
| Page number and offset | $p = A \operatorname{DIV} S \qquad d = A \operatorname{MOD} S$ | [[11 Equations\|11]] |
| Physical address | $P = f \times S + d$ | [[11 Equations\|11]] |
| Pages needed | $N = \left\lceil \frac{M}{S} \right\rceil$ | [[11 Equations\|11]] |
| Turnaround and waiting time | $T = C - A \qquad W = T - R$ | [[11 Equations\|11]] |
| Address of an array item | $A_i = B + i \times s$ | [[12 Equations\|12]] |
| Circular pointer | $p' = (p + 1) \bmod m$ | [[12 Equations\|12]] |
| Load factor | $L = \frac{n}{m}$ | [[12 Equations\|12]] |
| Dot product and angle | $u \cdot v = \sum_{i=1}^{n} u_i v_i \qquad \cos\theta = \frac{u \cdot v}{\lvert u \rvert \, \lvert v \rvert}$ | [[12 Equations\|12]] |
| Linear search, average comparisons | $\text{average} = \frac{n + 1}{2}$ | [[13 Equations\|13]] |
| Binary search, worst case | $C_{\max} = \lfloor \log_2 n \rfloor + 1$ | [[13 Equations\|13]] |
| Bubble and insertion sort, worst case | $\sum_{i=1}^{n-1} i = \frac{n(n-1)}{2}$ | [[13 Equations\|13]] |
| Merge sort | $T(n) \approx n \log_2 n$ | [[13 Equations\|13]] |
| Edges in a tree | $E = V - 1$ | [[14 Equations\|14]] |
| Relaxing an edge in Dijkstra's algorithm | $d(v) = \min\big(d(v),\ d(u) + w(u,v)\big)$ | [[14 Equations\|14]] |
| A* evaluation function | $f(n) = g(n) + h(n)$ | [[14 Equations\|14]] |
| Edges in a complete undirected graph | $E_{\max} = \frac{V(V-1)}{2}$ | [[14 Equations\|14]] |
| Bit rate and baud rate | $\text{bit rate} = \text{baud rate} \times \log_2 L$ | [[15 Equations\|15]] |
| Transmission time | $t = \frac{8S}{R} + \ell$ | [[15 Equations\|15]] |
| Usable hosts on a subnet | $N = 2^{32 - p} - 2$ | [[15 Equations\|15]] |
| PageRank | $PR(A) = (1 - d) + d \sum_{i=1}^{n} \frac{PR(T_i)}{C(T_i)}$ | [[15 Equations\|15]] |
| Size of a Cartesian product | $\lvert A \times B \rvert = \lvert A \rvert \cdot \lvert B \rvert$ | [[16 Equations\|16]] |
| Functional dependency | $X \rightarrow Y$ | [[16 Equations\|16]] |
| Third normal form | $\text{key} \rightarrow A \ \text{ and no } \ B \rightarrow A \ \text{ with } B \text{ non-key}$ | [[16 Equations\|16]] |
| Transition function of a Turing machine | $\delta(\text{state}, \text{read}) = (\text{new state}, \text{write}, \text{move})$ | [[17 Equations\|17]] |
| Rows in a state transition table | $\text{rows} = s \times k$ | [[17 Equations\|17]] |
| Strings of a given length | $N = k^{n}$ | [[17 Equations\|17]] |
| Same power | $\text{regular expressions} \equiv \text{finite state automata}$ | [[17 Equations\|17]] |
| Highest possible data protection fine | $F_{\max} = \max(17.5,\ 0.04\,T)$ | [[18 Equations\|18]] |
| Selection rate ratio | $r = \frac{a_1 / n_1}{a_2 / n_2}$ | [[18 Equations\|18]] |
| Energy used by a device | $E = \frac{P \times t}{1000}$ | [[18 Equations\|18]] |

## University Year 1
| Result | Formula | Chapter |
|---|---|---|
| Implication rewritten | $P \rightarrow Q \equiv \neg P \lor Q \equiv \neg Q \rightarrow \neg P$ | [[19 Equations\|19]] |
| Negating quantifiers | $\neg \forall x\, P(x) \equiv \exists x\, \neg P(x)$ | [[19 Equations\|19]] |
| De Morgan's law for sets | $\overline{A \cup B} = \overline{A} \cap \overline{B}$ | [[19 Equations\|19]] |
| Size of a power set and a product | $\lvert \mathcal{P}(A) \rvert = 2^{\lvert A \rvert}, \qquad \lvert A \times B \rvert = \lvert A \rvert \lvert B \rvert$ | [[19 Equations\|19]] |
| Inclusion-exclusion for two sets | $\lvert A \cup B \rvert = \lvert A \rvert + \lvert B \rvert - \lvert A \cap B \rvert$ | [[19 Equations\|19]] |
| The principle of induction | $P(0) \land \forall k\, \big(P(k) \rightarrow P(k+1)\big) \implies \forall n\, P(n)$ | [[20 Equations\|20]] |
| Sum of the first n integers | $\sum_{i=1}^{n} i = \frac{n(n+1)}{2}$ | [[20 Equations\|20]] |
| Geometric sum | $\sum_{i=0}^{n} r^i = \frac{r^{n+1} - 1}{r - 1}$ | [[20 Equations\|20]] |
| Using an invariant at the end of a loop | $\text{Inv} \land \neg \text{Cond} \implies \text{Post}$ | [[20 Equations\|20]] |
| Permutations and combinations | $P(n,k) = \frac{n!}{(n-k)!}, \qquad \binom{n}{k} = \frac{n!}{k!\,(n-k)!}$ | [[21 Equations\|21]] |
| Bayes' theorem | $\Pr(A \mid B) = \frac{\Pr(B \mid A)\Pr(A)}{\Pr(B \mid A)\Pr(A) + \Pr(B \mid \overline{A})\Pr(\overline{A})}$ | [[21 Equations\|21]] |
| Linearity of expectation | $E[X_1 + \dots + X_n] = E[X_1] + \dots + E[X_n]$ | [[21 Equations\|21]] |
| Birthday approximation | $\Pr(\text{collision}) \approx 1 - e^{-k(k-1)/(2m)}$ | [[21 Equations\|21]] |
| Binomial probability | $\Pr(X = k) = \binom{n}{k} p^k (1-p)^{n-k}$ | [[21 Equations\|21]] |
| Definition of Big-O | $f = O(g) \iff \exists c > 0\ \exists n_0\ \forall n \ge n_0 : f(n) \le c\,g(n)$ | [[22 Equations\|22]] |
| Master theorem, critical function | $T(n) = a\,T(n/b) + f(n), \qquad \text{compare } f(n) \text{ with } n^{\log_b a}$ | [[22 Equations\|22]] |
| Master theorem for a polynomial f | $f(n) = n^c: \quad T(n) = \begin{cases} \Theta(n^{\log_b a}) & c < \log_b a \\ \Theta(n^c \log n) & c = \log_b a \\ \Theta(n^c) & c > \log_b a \end{cases}$ | [[22 Equations\|22]] |
| Total work in a recursion tree | $T(n) = \sum_{i=0}^{\log_b n - 1} a^i f\!\left(\frac{n}{b^i}\right) + \Theta\!\left(n^{\log_b a}\right)$ | [[22 Equations\|22]] |
| Harmonic sum | $\sum_{i=1}^{n} \frac{1}{i} = \ln n + O(1)$ | [[22 Equations\|22]] |
| Load factor | $\alpha = \frac{n}{m}$ | [[23 Equations\|23]] |
| Expected cost with chaining | $E[\text{cost}] = \Theta(1 + \alpha)$ | [[23 Equations\|23]] |
| Probes with open addressing | $E[\text{probes, unsuccessful}] \le \frac{1}{1 - \alpha}$ | [[23 Equations\|23]] |
| Amortised cost by potential | $\hat{c}_i = c_i + \Phi_i - \Phi_{i-1}$ | [[23 Equations\|23]] |
| Copies in a doubling array | $\sum_{j=0}^{k} 2^j = 2^{k+1} - 1 < 2n$ | [[23 Equations\|23]] |
| Heap index rules (root at index 0) | $\text{left}(i)=2i+1,\quad \text{right}(i)=2i+2,\quad \text{parent}(i)=\left\lfloor \frac{i-1}{2} \right\rfloor$ | [[24 Equations\|24]] |
| Fewest nodes in an AVL tree | $N(h)=N(h-1)+N(h-2)+1,\quad N(0)=1,\ N(1)=2$ | [[24 Equations\|24]] |
| Height of a red-black tree | $h \le 2\log_2(n+1)$ | [[24 Equations\|24]] |
| Height of a B-tree | $h \le \log_t \frac{n+1}{2}$ | [[24 Equations\|24]] |
| Cost of building a heap | $\sum_{h\ge 0} \frac{n}{2^{h+1}}\cdot h = n$ | [[24 Equations\|24]] |
| Merge sort recurrence | $T(n)=2T\!\left(\frac{n}{2}\right)+\Theta(n)=\Theta(n\log n)$ | [[25 Equations\|25]] |
| Quicksort worst case | $T(n)=T(n-1)+\Theta(n)=\Theta(n^2)$ | [[25 Equations\|25]] |
| Comparison lower bound | $h \ge \lceil \log_2(n!) \rceil = \Omega(n\log n)$ | [[25 Equations\|25]] |
| Cost of radix sort | $T = \Theta\big(d\,(n+b)\big)$ | [[25 Equations\|25]] |
| Address of an array item | $A(i) = B + i\,s$ | [[26 Equations\|26]] |
| Address in a row-major 2D array | $A(i,j) = B + (i\,C + j)\,s$ | [[26 Equations\|26]] |
| Size of an address space | $M = 2^{n}\ \text{bytes}$ | [[26 Equations\|26]] |
| Aligned offset | $o' = \left\lceil \frac{o}{a} \right\rceil a$ | [[26 Equations\|26]] |
| 2-to-1 multiplexer | $Y = \overline{S}\cdot D_0 + S\cdot D_1$ | [[27 Equations\|27]] |
| Full adder | $S = A\oplus B\oplus C_{in},\qquad C_{out} = A\cdot B + C_{in}\cdot(A\oplus B)$ | [[27 Equations\|27]] |
| Subtraction with an adder | $A - B = A + \overline{B} + 1$ | [[27 Equations\|27]] |
| Minimum clock period | $T_{clk} \ge t_{cq} + t_{logic} + t_{su}$ | [[27 Equations\|27]] |
| Hold condition | $t_{cq} + t_{short} \ge t_h$ | [[27 Equations\|27]] |
| Performance equation | $T = IC \times CPI \times T_{clk} = \frac{IC\times CPI}{f}$ | [[28 Equations\|28]] |
| Average CPI | $CPI = \sum_i p_i \times CPI_i$ | [[28 Equations\|28]] |
| Amdahl's law | $S = \frac{1}{(1-p) + p/s}$ | [[28 Equations\|28]] |
| Branch target | $PC_{next} = \begin{cases} PC + imm & \text{if the branch is taken}\\ PC + 4 & \text{otherwise}\end{cases}$ | [[28 Equations\|28]] |

## University Year 2
| Result | Formula | Chapter |
|---|---|---|
| Cost of graph search | $T = O(V+E)$ | [[29 Equations\|29]] |
| Relaxation | $d[v] \leftarrow \min\big(d[v],\; d[u]+w(u,v)\big)$ | [[29 Equations\|29]] |
| Bellman-Ford running time | $T = O(VE)$ | [[29 Equations\|29]] |
| Floyd-Warshall recurrence | $D_k[i][j] = \min\big(D_{k-1}[i][j],\; D_{k-1}[i][k]+D_{k-1}[k][j]\big)$ | [[29 Equations\|29]] |
| Cost of a prefix-free code | $B = \sum_i f_i\,\ell_i$ | [[30 Equations\|30]] |
| Fractional knapsack ratio | $r_i = \frac{v_i}{w_i}$ | [[30 Equations\|30]] |
| Greedy set cover guarantee | $g \le \lceil k \ln n \rceil$ | [[30 Equations\|30]] |
| Running time of sort-based greedy algorithms | $T(n) = O(n\log n) + O(n) = O(n\log n)$ | [[30 Equations\|30]] |
| Running time of a dynamic program | $T = S \times W$ | [[31 Equations\|31]] |
| Longest common subsequence | $L(i,j)=\begin{cases}0 & i=0 \text{ or } j=0\\ L(i-1,j-1)+1 & x_i=y_j\\ \max(L(i-1,j),\,L(i,j-1)) & x_i\ne y_j\end{cases}$ | [[31 Equations\|31]] |
| Edit distance | $D(i,j)=\min\big(D(i-1,j)+1,\;D(i,j-1)+1,\;D(i-1,j-1)+c\big)$ | [[31 Equations\|31]] |
| 0/1 knapsack | $K(i,c)=\max\big(K(i-1,c),\;K(i-1,c-w_i)+v_i\big)$ | [[31 Equations\|31]] |
| Processes after repeated forks | $P = 2^{n}$ | [[32 Equations\|32]] |
| Context switch overhead | $L = \frac{s}{q+s}$ | [[32 Equations\|32]] |
| Cost of system calls in file reading | $N = \left\lceil \frac{B}{b} \right\rceil$ | [[32 Equations\|32]] |
| Turnaround, response and waiting time | $T_{turn}=T_{done}-T_{arr},\quad T_{resp}=T_{first}-T_{arr},\quad T_{wait}=T_{turn}-T_{burst}$ | [[33 Equations\|33]] |
| Exponential average of bursts | $\tau_{n+1}=\alpha\,t_n+(1-\alpha)\,\tau_n$ | [[33 Equations\|33]] |
| Longest wait in round robin | $W_{max}=(n-1)\,q$ | [[33 Equations\|33]] |
| CPU utilisation with context switches | $U=\frac{q}{q+s}$ | [[33 Equations\|33]] |
| Utilisation test for earliest deadline first | $\sum_i \frac{C_i}{T_i}\le 1$ | [[33 Equations\|33]] |
| Splitting a virtual address | $VPN=\left\lfloor \frac{VA}{P} \right\rfloor,\qquad offset = VA \bmod P$ | [[34 Equations\|34]] |
| Physical address | $PA = PFN\times P + offset$ | [[34 Equations\|34]] |
| Size of a single-level page table | $S = 2^{\,n-p}\times e$ | [[34 Equations\|34]] |
| Effective access time with a TLB | $EAT = h\,(t+m)+(1-h)\,(t+(k+1)\,m)$ | [[34 Equations\|34]] |
| Effective access time with page faults | $EAT=(1-p)\,m+p\,F$ | [[34 Equations\|34]] |
| Number of possible interleavings | $N=\frac{(a+b)!}{a!\,b!}$ | [[35 Equations\|35]] |
| Semaphore invariant | $v = v_0 + R - A,\qquad v\ge 0$ | [[35 Equations\|35]] |
| Range of an unprotected counter | $2 \le \text{final} \le n\,m$ | [[35 Equations\|35]] |
| Bounded buffer rule | $0 \le P - C \le B$ | [[35 Equations\|35]] |
| Disk access time | $T = T_{seek} + \frac{1}{2} \cdot \frac{60}{R} + \frac{S}{B}$ | [[36 Equations\|36]] |
| Largest file with indirect pointers | $S_{max} = B\left(d + p + p^2 + p^3\right), \quad p = \frac{B}{a}$ | [[36 Equations\|36]] |
| RAID 5 parity update | $P_{new} = P_{old} \oplus D_{old} \oplus D_{new}$ | [[36 Equations\|36]] |
| Write amplification from garbage collection | $W = \frac{1}{1-u}$ | [[36 Equations\|36]] |
| Window-limited throughput | $T = \min\left(R, \frac{W}{RTT}\right)$ | [[37 Equations\|37]] |
| Bandwidth-delay product | $BDP = R \times RTT$ | [[37 Equations\|37]] |
| Utilisation of a sliding window | $U = \min\left(1, \frac{N \cdot L/R}{RTT + L/R}\right)$ | [[37 Equations\|37]] |
| Retransmission timeout | $RTO = SRTT + 4 \cdot RTTVAR$ | [[37 Equations\|37]] |
| Throughput under random loss | $T \approx \frac{MSS}{RTT} \sqrt{\frac{3}{2p}}$ | [[37 Equations\|37]] |
| Hosts in a subnet | $H = 2^{32-n} - 2$ | [[38 Equations\|38]] |
| Bellman-Ford equation | $D_x(y) = \min_{v} \left\{ c(x,v) + D_v(y) \right\}$ | [[38 Equations\|38]] |
| Number of IPv4 fragments | $F = \left\lceil \frac{L - 20}{8 \lfloor (M - 20)/8 \rfloor} \right\rceil$ | [[38 Equations\|38]] |
| Subnets in a block | $S = 2^{m-n}$ | [[38 Equations\|38]] |

## University Year 3
| Result | Formula | Chapter |
|---|---|---|
| Max-flow min-cut theorem | $\max_f \lvert f \rvert = \min_{(S,T)} c(S,T)$ | [[39 Equations\|39]] |
| Residual capacity | $c_f(u,v) = c(u,v) - f(u,v), \qquad c_f(v,u) = f(u,v)$ | [[39 Equations\|39]] |
| Running times | $T_{FF} = O(E \lvert f^* \rvert), \qquad T_{EK} = O(V E^2)$ | [[39 Equations\|39]] |
| Hall's condition | $\lvert N(X) \rvert \ge \lvert X \rvert \quad \text{for every } X \subseteq L$ | [[39 Equations\|39]] |
| Reduction | $A \le_p B: \quad x \in A \iff f(x) \in B$ | [[40 Equations\|40]] |
| Independent set and vertex cover | $\alpha(G) + \tau(G) = \lvert V \rvert$ | [[40 Equations\|40]] |
| Approximation ratio | $OPT \le C \le \rho \cdot OPT$ | [[40 Equations\|40]] |
| Consequence of one fast algorithm | $B \text{ is NP-complete and } B \in P \;\Rightarrow\; P = NP$ | [[40 Equations\|40]] |
| Size of the subset construction | $\lvert Q_{DFA} \rvert \le 2^{\lvert Q_{NFA} \rvert}$ | [[41 Equations\|41]] |
| Pumping lemma | $w = xyz, \quad \lvert xy \rvert \le p, \quad \lvert y \rvert \ge 1, \quad xy^iz \in L \text{ for all } i \ge 0$ | [[41 Equations\|41]] |
| Remainder automaton | $\delta(r, b) = (2r + b) \bmod k$ | [[41 Equations\|41]] |
| Decidable means recognisable both ways | $L \text{ decidable} \iff L \text{ and } \overline{L} \text{ recognisable}$ | [[41 Equations\|41]] |
| Average memory access time | $AMAT = t_{hit} + m \times t_{penalty}$ | [[42 Equations\|42]] |
| Address fields | $b = \log_2 B, \qquad s = \log_2 \frac{C}{B E}, \qquad t = a - s - b$ | [[42 Equations\|42]] |
| Pipeline cycles | $N = k + (n - 1) + \text{stalls}$ | [[42 Equations\|42]] |
| CPI with branch prediction | $CPI = 1 + f \times m \times p$ | [[42 Equations\|42]] |
| Processor time | $T = I \times CPI \times t_{cycle}$ | [[42 Equations\|42]] |
| Amdahl's law | $S_p = \frac{1}{s + \frac{1-s}{p}}$ | [[43 Equations\|43]] |
| Gustafson's law | $S_p = p - s'(p - 1)$ | [[43 Equations\|43]] |
| Greedy scheduling bound | $\max\left(\frac{T_1}{p}, T_\infty\right) \le T_p \le \frac{T_1}{p} + T_\infty$ | [[43 Equations\|43]] |
| Dynamic power | $P = C V^2 f$ | [[43 Equations\|43]] |
| Nested page walk | $R = (g + 1)(h + 1) - 1$ | [[44 Equations\|44]] |
| Overhead of traps | $\text{overhead} = r \times t$ | [[44 Equations\|44]] |
| Unix mode digit | $d = 4r + 2w + x$ | [[44 Equations\|44]] |
| RSA | $c = m^e \bmod n, \qquad m = c^d \bmod n, \qquad ed \equiv 1 \pmod{\varphi(n)}$ | [[45 Equations\|45]] |
| Euler's totient for two primes | $\varphi(pq) = (p-1)(q-1)$ | [[45 Equations\|45]] |
| Diffie-Hellman | $K = B^a \bmod p = A^b \bmod p = g^{ab} \bmod p$ | [[45 Equations\|45]] |
| Number of pairwise keys | $N = \frac{n(n-1)}{2}$ | [[45 Equations\|45]] |
| Birthday bound | $q \approx 2^{n/2}$ | [[45 Equations\|45]] |
| Lamport clock rule on receipt | $L \leftarrow \max(L, L_m) + 1$ | [[46 Equations\|46]] |
| Quorum condition | $R + W > N$ | [[46 Equations\|46]] |
| Servers needed for f faults | $N_{crash} = 2f + 1, \qquad N_{Byzantine} = 3f + 1$ | [[46 Equations\|46]] |
| Availability of n replicas | $A = 1 - (1 - a)^n$ | [[46 Equations\|46]] |
| Clock offset estimate | $\theta = \frac{(t_1 - t_0) + (t_2 - t_3)}{2}$ | [[46 Equations\|46]] |

> [!pagefoot]
> [[Look Up|← Back to Look Up]] [[00 Home|⌂ Home]]
