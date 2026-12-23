---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 41
page: "source"
tags: ["oc/ch41", "oc/source"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 41"]]})
```

> [!tabs]
> **Source** [[41 Simple Notes|Simple]] [[41 Derivations|Proofs]] [[41 Flashcards|Flashcards]] [[41 Practice Questions|Questions]] [[41 Exam Paper|Paper]] [[41 Definitions|Defs]] [[41 Equations|Eqns]] [[40 Source Notes|◀ 40]] [[42 Source Notes|42 ▶]]

# 41 · Automata and computability

> [!lede]
> The full notes for chapter 41, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 41 · Source Notes
> Written for this site from read alongside *Introduction to Theory of Computation* (Maheshwari, Smid), with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 41, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 41})
```

## Contents
[[#41.1 Languages and finite automata|41.1]] · [[#41.2 Nondeterminism and the subset construction|41.2]] · [[#41.3 Regular expressions and closure|41.3]] · [[#41.4 The pumping lemma|41.4]] · [[#41.5 Context-free grammars|41.5]] · [[#41.6 Turing machines, decidability and the halting problem|41.6]] · [[#41.7 Reductions and Rice's theorem|41.7]]

## 41.1 Languages and finite automata

> [!sec]- Read 41.1
> An **alphabet** $\Sigma$ is a finite set of symbols. A string is a finite sequence of them, with $\varepsilon$ for the empty string. A **language** is any set of strings. Every yes or no question about strings is a language: the set of strings for which the answer is yes.
>
> A **deterministic finite automaton** (DFA) is a machine with a fixed number of states and no other memory. It has a set of states $Q$, an alphabet $\Sigma$, a transition function $\delta : Q \times \Sigma \to Q$, a start state and a set of accepting states. It reads the input once, one symbol at a time, and accepts if it ends in an accepting state. The languages that DFAs can recognise are the **regular languages**.
>
> > [!example] Binary numbers divisible by 3
> > Use one state for each remainder: 0, 1 and 2. Start in 0 and accept in 0.
> > Reading a bit $b$ changes the value from $v$ to $2v + b$, so the remainder $r$ becomes $(2r + b) \bmod 3$.
> > For 10101: 0, then 1, 2, 2, 1, 0. It accepts, and $21 = 3 \times 7$.
>
> ```python
> def run_dfa(delta, start, accept, s):
>     q = start
>     for c in s:
>         q = delta[q, c]
>     return q in accept
>
> div3 = {(r, b): (2 * r + int(b)) % 3 for r in range(3) for b in "01"}
> print(run_dfa(div3, 0, {0}, "10101"))   # True
> print(run_dfa(div3, 0, {0}, "1011"))    # False
> ```
>
> The way to design a DFA is to ask what must be remembered about the input so far. Each possible memory is a state, and a proof of correctness is an induction on the length of the string: after reading $w$, the machine is in the state that describes $w$.


## 41.2 Nondeterminism and the subset construction

> [!sec]- Read 41.2
> In a **nondeterministic finite automaton** (NFA) a state may have several transitions on one symbol, or none, and may move without reading anything (an $\varepsilon$-transition). The NFA accepts if at least one sequence of choices ends in an accepting state.
>
> NFAs are often much easier to design, but they recognise exactly the same languages. The **subset construction** turns an NFA into a DFA whose states are sets of NFA states: the set of all places the NFA could be. Start with the start state and everything reachable from it by $\varepsilon$-moves. From set $S$ on symbol $a$, go to every state reachable from $S$ by $a$ and then any $\varepsilon$-moves. A set accepts if it contains an accepting NFA state.
>
> ```python
> def subset(nfa, start, alphabet):         # an NFA with no empty moves
>     first = frozenset([start])
>     dfa, todo = {}, [first]
>     while todo:
>         S = todo.pop()
>         if S in dfa:
>             continue
>         dfa[S] = {a: frozenset(t for q in S for t in nfa.get((q, a), ()))
>                   for a in alphabet}
>         todo += dfa[S].values()
>     return dfa
>
> # strings whose third symbol from the end is 1
> nfa = {(0, "0"): [0], (0, "1"): [0, 1], (1, "0"): [2], (1, "1"): [2],
>        (2, "0"): [3], (2, "1"): [3]}
> print(len(subset(nfa, 0, "01")))   # 8
> ```
>
> An NFA with $n$ states gives a DFA with at most $2^n$ states. The example shows that a big increase can be unavoidable. For "the $k$th symbol from the end is 1", the NFA needs $k+1$ states, but any DFA must remember the last $k$ symbols and so needs $2^k$ states.
>
> > [!example] Following the sets by hand
> > Using the NFA in the code on input 101: start $\{0\}$.
> > Read 1: $\{0,1\}$. Read 0: $\{0,2\}$. Read 1: $\{0,1,3\}$.
> > The set contains the accepting state 3, so 101 is accepted. Its third symbol from the end is 1.


## 41.3 Regular expressions and closure

> [!sec]- Read 41.3
> **Regular expressions** describe languages using single symbols, $\varepsilon$, union, concatenation and star (zero or more copies). **Kleene's theorem** says that regular expressions, NFAs and DFAs all describe the same class.
>
> In one direction, build an NFA from the expression piece by piece, joining smaller machines with $\varepsilon$-moves (Thompson's construction). This is how some search tools work, and they run in time proportional to the pattern length times the text length. In the other direction, remove the states of an automaton one at a time and label the remaining arrows with expressions until only one arrow is left.
>
> Regular languages have strong **closure properties**. If $A$ and $B$ are regular, so are:
>
> - the complement of $A$: swap accepting and non-accepting states in a DFA (this fails for an NFA);
> - $A \cup B$ and $A \cap B$: run both DFAs side by side in a **product automaton** whose states are pairs;
> - $AB$, $A^*$ and the reversal of $A$.
>
> Closure also gives easy proofs. If $A$ is regular and $A \cap B$ is not, then $B$ cannot be regular.
>
> Every regular language has a unique smallest DFA, apart from the names of the states. The **Myhill-Nerode theorem** explains it. Call two strings distinguishable if some ending makes one accepted and the other not. The number of states in the smallest DFA is the largest number of strings that are pairwise distinguishable, and the language is regular exactly when that number is finite. Many libraries called "regex" include back-references, which go beyond regular languages and can make matching very slow.


## 41.4 The pumping lemma

> [!sec]- Read 41.4
> A DFA with $p$ states that reads $p$ or more symbols must visit some state twice, by the pigeonhole principle. The part of the input between the two visits is a loop, and it can be repeated or removed without changing the result.
>
> **Pumping lemma**: if $L$ is regular, there is a number $p$ such that every $w \in L$ with $\lvert w \rvert \ge p$ can be split as $w = xyz$ with
>
> 1. $\lvert xy \rvert \le p$,
> 2. $\lvert y \rvert \ge 1$,
> 3. $xy^iz \in L$ for every $i \ge 0$.
>
> The lemma is used to show that a language is not regular. It works like a game. Your opponent claims a pumping length $p$. You choose a string $w \in L$ of length at least $p$. The opponent chooses the split. You choose $i$ so that $xy^iz \notin L$. You must be able to win against every legal split.
>
> > [!example] $L = \{0^n1^n : n \ge 0\}$ is not regular
> > Suppose that it is, with pumping length $p$. Choose $w = 0^p1^p$.
> > Since $\lvert xy \rvert \le p$, both $x$ and $y$ lie inside the zeros, so $y = 0^k$ with $k \ge 1$.
> > Take $i = 2$: $xy^2z = 0^{p+k}1^p$, which has more zeros than ones.
> > It is not in $L$, which contradicts the lemma. So $L$ is not regular.
>
> The intuition is that a finite machine cannot count without limit. The lemma works in one direction only. Some non-regular languages also satisfy its conditions, so passing the test proves nothing. To prove that a language is regular, give a DFA, an NFA or a regular expression.


## 41.5 Context-free grammars

> [!sec]- Read 41.5
> A **context-free grammar** (CFG) has variables, terminal symbols, a start variable and rules that replace a single variable by a string. For $0^n1^n$ two rules are enough:
>
> ```text
> S -> 0 S 1
> S -> (empty)
> ```
>
> A string is in the language if it can be derived from $S$. The derivation is drawn as a **parse tree**. A grammar is **ambiguous** if some string has two different parse trees. The grammar `E -> E + E | E * E | n` is ambiguous, because `n + n * n` can be grouped in two ways. Compilers avoid this by using one variable per precedence level:
>
> ```text
> E -> E + T | T
> T -> T * F | F
> F -> ( E ) | n
> ```
>
> The machine that matches this class is the **pushdown automaton**: an NFA with an unlimited stack. For $0^n1^n$ it pushes each 0 and pops one for each 1. Every regular language is context-free, but not the other way round. Two stacks would give the full power of a Turing machine.
>
> Context-free languages have limits as well. $\{a^nb^nc^n\}$ is not context-free, because one stack can compare two counts but not three. This shows that the class is not closed under intersection: $\{a^nb^nc^m\}$ and $\{a^mb^nc^n\}$ are both context-free, and their intersection is $\{a^nb^nc^n\}$.
>
> Any CFG can be rewritten in **Chomsky normal form**, where every rule is $A \to BC$ or $A \to a$ (with a special rule for the empty string). The CYK algorithm then decides membership in $O(n^3)$ time by dynamic programming over substrings.


## 41.6 Turing machines, decidability and the halting problem

> [!sec]- Read 41.6
> A **Turing machine** has a finite control and an unlimited tape that it can read, write and move along. The **Church-Turing thesis** says that anything we would call an algorithm can be carried out by one. It is a thesis, not a theorem, because "algorithm" is an informal idea.
>
> - A language is **decidable** if some Turing machine halts on every input with the right answer.
> - It is **recognisable** if some machine accepts exactly the strings in it, but may run for ever on the others.
>
> A language is decidable exactly when both it and its complement are recognisable: run both machines in alternate steps, and one of them must accept.
>
> The **halting problem** asks whether program $P$ halts on input $x$. It is recognisable, since we can simply run $P$. It is not decidable.
>
> > [!example] The halting problem is undecidable
> > Suppose `halts(P, x)` always returns the right answer.
> > Define `D(P)`: if `halts(P, P)` is true then loop for ever, otherwise stop.
> > Now run `D(D)`.
> > If it halts, then `halts(D, D)` was true, so it loops. Contradiction.
> > If it loops, then `halts(D, D)` was false, so it stops. Contradiction.
> > So `halts` cannot exist.
>
> There is also a counting argument. Programs are finite strings, so there are countably many, but there are uncountably many languages. Most languages are therefore not even recognisable.


## 41.7 Reductions and Rice's theorem

> [!sec]- Read 41.7
> To show that another problem $B$ is undecidable, reduce a known undecidable problem $A$ to it: show how a decider for $B$ would give a decider for $A$. The logic is the same as for NP-completeness, but time does not matter, only computability.
>
> > [!example] "Does this program ever print hello?" is undecidable
> > Given $P$ and $x$, write a new program $Q$: run $P$ on $x$ with its output thrown away, then print hello.
> > $Q$ prints hello exactly when $P$ halts on $x$.
> > A decider for "prints hello" would therefore decide halting. None exists.
>
> **Rice's theorem** covers a whole family at once. A **semantic property** is one that depends only on the language a program recognises (or the function it computes), not on its code. A property is trivial if all programs have it or none do. The theorem says that every non-trivial semantic property is undecidable. So no tool can decide in general whether a program computes a constant function, accepts the empty string, or is equivalent to another program.
>
> The theorem says nothing about syntactic questions such as "does this program contain more than 100 lines?", or about bounded ones such as "does it halt within 1000 steps?", which can be decided by running it.
>
> This is why static analysers must compromise. A compiler's type checker rejects some programs that would never go wrong. Other tools miss some errors, or answer "don't know". They are not badly written. A perfect one is impossible.
>
> | Class | Machine | Example | Is membership decidable? |
> |---|---|---|---|
> | Regular | Finite automaton | even number of 1s | Yes, linear time |
> | Context-free | Pushdown automaton | $0^n1^n$ | Yes, $O(n^3)$ |
> | Decidable | Turing machine that always halts | $a^nb^nc^n$ | Yes |
> | Recognisable | Turing machine | halting problem | Not in general |

## Key Terms

[[41 Definitions#Language|language]], [[41 Definitions#DFA|DFA]], [[41 Definitions#NFA|NFA]], [[41 Definitions#Regular language|regular language]], [[41 Definitions#Subset construction|subset construction]], [[41 Definitions#Pumping lemma|pumping lemma]], [[41 Definitions#Context-free grammar|context-free grammar]], [[41 Definitions#Ambiguous grammar|ambiguous grammar]], [[41 Definitions#Pushdown automaton|pushdown automaton]], [[41 Definitions#Decidable|decidable]], [[41 Definitions#Recognisable|recognisable]], [[41 Definitions#Halting problem|halting problem]], [[41 Definitions#Rice's theorem|rice's theorem]]

## Summary

Simple machines recognise simple languages, stronger machines recognise more, and some questions cannot be answered by any machine.

---
Worked problems are in [[41 Practice Questions]] and the chapter paper is [[41 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 41})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 41, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
