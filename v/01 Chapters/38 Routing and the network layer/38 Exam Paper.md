---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 38
page: "paper"
paper: "CH38"
marks: 59
type: "paper"
markscheme: "38 Mark Scheme"
chapters: [38]
tags: ["oc/paper", "oc/ch38"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 38"]]})
```

> [!tabs]
> [[38 Source Notes|Source]] [[38 Simple Notes|Simple]] [[38 Derivations|Proofs]] [[38 Flashcards|Flashcards]] [[38 Practice Questions|Questions]] **Paper** [[38 Mark Scheme|Mark scheme]] [[38 Definitions|Defs]] [[38 Equations|Eqns]] [[37 Exam Paper|◀ 37]] [[39 Exam Paper|39 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/38 Routing and the network layer/38 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH38 · Chapter paper
> **Chapter 38: Routing and the network layer**
> Time allowed: **1 hour** · Total: **59 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[38 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/38 Routing and the network layer/38 Exam Paper.md", "code": "CH38", "mins": 60, "qs": [[1, 10], [2, 11], [3, 11], [4, 11], [5, 10], [6, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH38", "paper": "01 Chapters/38 Routing and the network layer/38 Exam Paper.md", "marks": 59, "mins": 60, "chapter": 38})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH38", "where": "paper", "marks": 59, "ms": "01 Chapters/38 Routing and the network layer/38 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/38 Routing and the network layer/38 Exam Paper.md", "ms": "01 Chapters/38 Routing and the network layer/38 Mark Scheme.md", "code": "CH38", "marks": 59})
```

<span class="xq">1</span> This question is about **subnet addresses**.

<span class="xp">(a)</span> A host has the address 192.168.27.234/20. What is the broadcast address of its subnet? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A link state router A has this map (undirected links with costs): A-B 11, A-D 2, B-C 6, B-D 4, C-E 3, D-E 8. What is the least cost from A to C? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> An IPv4 packet of 1620 bytes, including a 20-byte header, must cross a link with an MTU of 1200 bytes. Every fragment also has a 20-byte header. How many fragments are needed? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Router X has neighbours A (link cost 3), B (link cost 2), C (link cost 8). Their advertised distances to network Z are A: 11, B: 4, C: 13. What is X's new distance to Z? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **subnet addresses**.

<span class="xp">(a)</span> A host has the address 172.23.50.102/22. What is the broadcast address of its subnet? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A subnet must hold 25 hosts. What is the longest prefix length that has room for them? Give just the number after the slash. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A forwarding table has these rows: 203.38.66.0/24 to A; 203.38.0.0/16 to D; 203.0.0.0/8 to F; 0.0.0.0/0 to G; 203.38.64.0/19 to B. To which output is a packet for 203.38.172.191 sent? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Router X has neighbours A (link cost 3), B (link cost 7), C (link cost 7), D (link cost 6). Their advertised distances to network Z are A: 2, B: 11, C: 6, D: 12. What is X's new distance to Z? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> An IPv4 packet of 4120 bytes, including a 20-byte header, must cross a link with an MTU of 1000 bytes. Every fragment also has a 20-byte header. All fragments except the last are as large as possible. How many bytes of data are in the last fragment? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **distance vector update**.

<span class="xp">(a)</span> Router X has neighbours A (link cost 8), B (link cost 6), C (link cost 7). Their advertised distances to network Z are A: 9, B: 2, C: 11. What is X's new distance to Z? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A forwarding table has these rows: 192.0.0.0/8 to F; 192.15.0.0/16 to A; 192.15.0.0/20 to D; 0.0.0.0/0 to E; 192.15.1.0/24 to G. To which output is a packet for 192.165.184.250 sent? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A host has the address 10.182.145.201/18. What is the network address of its subnet? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> How many usable host addresses are there in the subnet 192.168.154.192/26? (Leave out the network and broadcast addresses.) <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> An IPv4 packet of 2300 bytes, including a 20-byte header, must cross a link with an MTU of 1400 bytes. Every fragment also has a 20-byte header. All fragments except the last are as large as possible. How many bytes of data are in the last fragment? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">4</span> This question is about **subnet addresses**.

<span class="xp">(a)</span> A host has the address 172.24.143.235/19. What is the broadcast address of its subnet? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A subnet must hold 120 hosts. What is the longest prefix length that has room for them? Give just the number after the slash. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A forwarding table has these rows: 192.188.128.0/20 to G; 192.188.135.0/24 to C; 192.188.0.0/16 to E; 0.0.0.0/0 to A; 192.0.0.0/8 to D. To which output is a packet for 192.188.135.113 sent? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A link state router A has this map (undirected links with costs): A-B 2, A-C 1, A-E 6, B-C 10, C-D 8. What is the least cost from A to D? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> Router X has neighbours A (link cost 8), B (link cost 8), C (link cost 9), D (link cost 4). Their advertised distances to network Z are A: 5, B: 9, C: 3, D: 7. What is X's new distance to Z? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **link state routing**.

<span class="xp">(a)</span> A link state router A has this map (undirected links with costs): A-B 8, A-C 4, B-C 10, B-D 5, B-E 9, C-D 8. It runs Dijkstra's algorithm from itself. List all the routers in the order their distances become final, starting with A. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> An IPv4 packet of 1800 bytes, including a 20-byte header, must cross a link with an MTU of 800 bytes. Every fragment also has a 20-byte header. All fragments except the last are as large as possible. List the values of the fragment offset field, in units of 8 bytes. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A forwarding table has these rows: 192.19.39.0/24 to G; 192.19.32.0/19 to C; 0.0.0.0/0 to E; 192.19.0.0/16 to A; 192.0.0.0/8 to B. To which output is a packet for 192.19.85.8 sent? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> How many usable host addresses are there in the subnet 192.168.100.0/22? (Leave out the network and broadcast addresses.) <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> Discuss why the internet uses one kind of routing protocol inside a network and a different kind between networks. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
