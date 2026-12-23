---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 15
page: "paper"
paper: "CH15"
marks: 58
type: "paper"
markscheme: "15 Mark Scheme"
chapters: [15]
tags: ["oc/paper", "oc/ch15"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 15"]]})
```

> [!tabs]
> [[15 Source Notes|Source]] [[15 Simple Notes|Simple]] [[15 Derivations|Proofs]] [[15 Flashcards|Flashcards]] [[15 Practice Questions|Questions]] **Paper** [[15 Mark Scheme|Mark scheme]] [[15 Definitions|Defs]] [[15 Equations|Eqns]] [[14 Exam Paper|◀ 14]] [[16 Exam Paper|16 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/15 Networks and the internet/15 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH15 · Chapter paper
> **Chapter 15: Networks and the internet**
> Time allowed: **1 hour** · Total: **58 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[15 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/15 Networks and the internet/15 Exam Paper.md", "code": "CH15", "mins": 60, "qs": [[1, 10], [2, 11], [3, 11], [4, 10], [5, 10], [6, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH15", "paper": "01 Chapters/15 Networks and the internet/15 Exam Paper.md", "marks": 58, "mins": 60, "chapter": 15})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH15", "where": "paper", "marks": 58, "ms": "01 Chapters/15 Networks and the internet/15 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/15 Networks and the internet/15 Exam Paper.md", "ms": "01 Chapters/15 Networks and the internet/15 Mark Scheme.md", "code": "CH15", "marks": 58})
```

<span class="xq">1</span> This question is about **transmission**.

<span class="xp">(a)</span> A signal can take 64 different levels and changes 1200 times a second. What is the bit rate in bits per second? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Page A is linked to by T1 (PageRank 1, 3 outgoing links), T2 (PageRank 1.2, 1 outgoing link). Use $PR(A) = (1 - d) + d \sum PR(T_i)/C(T_i)$ with $d = 0.85$ to find the PageRank of A to 3 significant figures. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A 45,111-byte message is split into packets. Each holds at most 500 bytes of data and has a 40-byte header. How many bytes are sent in total? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> How many seconds does it take to send a 41 MB file over a 100 Mbit/s link? Use 1 MB = 1,000,000 bytes and 1 Mbit = 1,000,000 bits, and ignore latency and overheads. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **subnet masks**.

<span class="xp">(a)</span> A device has IP address 172.16.250.201 and subnet mask 255.255.255.192. What is its network identifier (network address)? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A client at 10.213.243.198 uses client port 59587 to connect to a server that offers HTTPS on its well-known port. What is the destination port number in the client's segments? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> How many seconds does it take to send a 21 MB file over a 50 Mbit/s link? Use 1 MB = 1,000,000 bytes and 1 Mbit = 1,000,000 bits, and ignore latency and overheads. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> What is the broadcast address of the subnet that contains 10.159.45.78 with mask 255.255.255.192? The broadcast address has every host bit set to 1. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> A link has a bit rate of 10000 bits per second and a baud rate of 5000. How many different signal levels does it use? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **port numbers**.

<span class="xp">(a)</span> A client at 192.168.81.213 uses client port 50494 to connect to a server that offers HTTP on its well-known port. What is the destination port number in the client's segments? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> An IPv4 subnet uses a /29 prefix. How many addresses can be given to devices? The network and broadcast addresses cannot be used. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> How many seconds does it take to send a 61 MB file over a 25 Mbit/s link? Use 1 MB = 1,000,000 bytes and 1 Mbit = 1,000,000 bits, and ignore latency and overheads. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A 75,456-byte message is split into packets. Each holds at most 1460 bytes of data and has a 20-byte header. How many bytes are sent in total? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> A signal can take 32 different levels and changes 5000 times a second. What is the bit rate in bits per second? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **port numbers**.

<span class="xp">(a)</span> A client at 172.18.123.246 uses client port 54630 to connect to a server that offers POP3 on its well-known port. What is the destination port number in the client's segments? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> How many seconds does it take to send a 30 MB file over a 20 Mbit/s link? Use 1 MB = 1,000,000 bytes and 1 Mbit = 1,000,000 bits, and ignore latency and overheads. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> What is the broadcast address of the subnet that contains 10.44.124.56 with mask 255.255.255.248? The broadcast address has every host bit set to 1. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A 25,758-byte message is split into packets that each hold at most 1460 bytes of data. How many packets are needed? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> A signal can take 64 different levels and changes 2500 times a second. What is the bit rate in bits per second? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **packets**.

<span class="xp">(a)</span> A 23,076-byte message is split into packets that each hold at most 1400 bytes of data. How many packets are needed? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A device has IP address 192.168.9.241 and subnet mask 255.255.255.192. What is its network identifier (network address)? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A signal can take 32 different levels and changes 9600 times a second. What is the bit rate in bits per second? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Page A is linked to by T1 (PageRank 2, 5 outgoing links), T2 (PageRank 1, 5 outgoing links). Use $PR(A) = (1 - d) + d \sum PR(T_i)/C(T_i)$ with $d = 0.85$ to find the PageRank of A to 3 significant figures. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A college with 800 students is choosing between a client-server network and a peer-to-peer network. Discuss which is more suitable. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
