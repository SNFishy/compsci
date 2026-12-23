---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 37
page: "paper"
paper: "CH37"
marks: 60
type: "paper"
markscheme: "37 Mark Scheme"
chapters: [37]
tags: ["oc/paper", "oc/ch37"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 37"]]})
```

> [!tabs]
> [[37 Source Notes|Source]] [[37 Simple Notes|Simple]] [[37 Derivations|Proofs]] [[37 Flashcards|Flashcards]] [[37 Practice Questions|Questions]] **Paper** [[37 Mark Scheme|Mark scheme]] [[37 Definitions|Defs]] [[37 Equations|Eqns]] [[36 Exam Paper|◀ 36]] [[38 Exam Paper|38 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/37 TCP and UDP/37 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH37 · Chapter paper
> **Chapter 37: TCP and UDP**
> Time allowed: **1 hour** · Total: **60 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[37 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/37 TCP and UDP/37 Exam Paper.md", "code": "CH37", "mins": 60, "qs": [[1, 11], [2, 11], [3, 11], [4, 11], [5, 10], [6, 6]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH37", "paper": "01 Chapters/37 TCP and UDP/37 Exam Paper.md", "marks": 60, "mins": 60, "chapter": 37})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH37", "where": "paper", "marks": 60, "ms": "01 Chapters/37 TCP and UDP/37 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/37 TCP and UDP/37 Exam Paper.md", "ms": "01 Chapters/37 TCP and UDP/37 Mark Scheme.md", "code": "CH37", "marks": 60})
```

<span class="xq">1</span> This question is about **congestion window**.

<span class="xp">(a)</span> A TCP Reno connection starts with `cwnd` = 1 and `ssthresh` = 8 segments. In slow start `cwnd` doubles each round trip but does not go above `ssthresh`. After that it rises by 1 each round trip. At the end of round trip 6, a timeout occurs. List `cwnd` for round trips 1 to 10. (After duplicate ACKs, `cwnd` continues from the new `ssthresh`. After a timeout it restarts at 1.) <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A path has a rate of 1000 Mbit/s and a round-trip time of 200 ms. What window, in bytes, is needed to keep it full? (1 Mbit = 1000000 bits.) <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A TCP connection has a window of 32000 bytes and a round-trip time of 160 ms on a path whose slowest link is 50 Mbit/s. With no loss and no header overhead, what is its maximum throughput in Mbit/s? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A client opens a TCP connection with a SYN that has sequence number 6339. It then sends 3 segments with 1200, 400, 500 bytes of data. Everything arrives. What acknowledgement number does the server finally send? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **bandwidth-delay product**.

<span class="xp">(a)</span> A path has a rate of 1000 Mbit/s and a round-trip time of 200 ms. What window, in bytes, is needed to keep it full? (1 Mbit = 1000000 bits.) <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Packets of 1500 bytes are sent over a 2 Mbit/s link with a round-trip time of 10 ms, using a sliding window of 10 packets. The time to send ACKs is ignored and nothing is lost. What percentage of the time is the link busy? Use $U = N(L/R)/(RTT + L/R)$, up to 100%. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A TCP connection has a window of 500000 bytes and a round-trip time of 50 ms on a path whose slowest link is 50 Mbit/s. With no loss and no header overhead, what is its maximum throughput in Mbit/s? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A TCP sender has SRTT = 160 ms and RTTVAR = 10 ms. A new sample of 96 ms arrives. Update RTTVAR first with $\beta = 1/4$ (using the old SRTT), then SRTT with $\alpha = 1/8$. What is the new RTO = SRTT + 4 × RTTVAR in ms, ignoring any minimum? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **timeout estimation**.

<span class="xp">(a)</span> A TCP sender has SRTT = 160 ms and RTTVAR = 8 ms. A new sample of 60 ms arrives. Update RTTVAR first with $\beta = 1/4$ (using the old SRTT), then SRTT with $\alpha = 1/8$. What is the new RTO = SRTT + 4 × RTTVAR in ms, ignoring any minimum? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A client opens a TCP connection with a SYN that has sequence number 8237. It then sends 3 segments with 200, 1300, 900 bytes of data, followed by a FIN with no data. Everything arrives. What acknowledgement number does the server finally send? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A TCP Reno connection starts with `cwnd` = 1 and `ssthresh` = 8 segments. In slow start `cwnd` doubles each round trip but does not go above `ssthresh`. After that it rises by 1 each round trip. At the end of round trip 6, three duplicate ACKs arrive. List `cwnd` for round trips 1 to 10. (After duplicate ACKs, `cwnd` continues from the new `ssthresh`. After a timeout it restarts at 1.) <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A path has a rate of 20 Mbit/s and a round-trip time of 60 ms. What window, in bytes, is needed to keep it full? (1 Mbit = 1000000 bits.) <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **bandwidth-delay product**.

<span class="xp">(a)</span> A path has a rate of 1000 Mbit/s and a round-trip time of 40 ms. What window, in bytes, is needed to keep it full? (1 Mbit = 1000000 bits.) <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A TCP sender has SRTT = 100 ms and RTTVAR = 4 ms. A new sample of 60 ms arrives. Update RTTVAR first with $\beta = 1/4$ (using the old SRTT), then SRTT with $\alpha = 1/8$. What is the new RTO = SRTT + 4 × RTTVAR in ms, ignoring any minimum? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A TCP Reno connection starts with `cwnd` = 1 and `ssthresh` = 4 segments. In slow start `cwnd` doubles each round trip but does not go above `ssthresh`. After that it rises by 1 each round trip. At the end of round trip 5, a timeout occurs. List `cwnd` for round trips 1 to 9. (After duplicate ACKs, `cwnd` continues from the new `ssthresh`. After a timeout it restarts at 1.) <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> A client opens a TCP connection with a SYN that has sequence number 6449. It then sends 3 segments with 1300, 100, 300 bytes of data. Everything arrives. What acknowledgement number does the server finally send? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **cumulative acknowledgements**.

<span class="xp">(a)</span> A TCP sender sends 7 segments of 1000 bytes, the first with sequence number 5901. Segment number 3 is lost and the others arrive in order. The receiver keeps out-of-order data and sends one ACK for each segment that arrives. List the acknowledgement numbers it sends. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> A TCP Reno connection starts with `cwnd` = 1 and `ssthresh` = 8 segments. In slow start `cwnd` doubles each round trip but does not go above `ssthresh`. After that it rises by 1 each round trip. At the end of round trip 6, a timeout occurs. List `cwnd` for round trips 1 to 10. (After duplicate ACKs, `cwnd` continues from the new `ssthresh`. After a timeout it restarts at 1.) <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> A TCP sender has SRTT = 80 ms and RTTVAR = 8 ms. A new sample of 152 ms arrives. Update RTTVAR first with $\beta = 1/4$ (using the old SRTT), then SRTT with $\alpha = 1/8$. What is the new RTO = SRTT + 4 × RTTVAR in ms, ignoring any minimum? <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">6</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A company moves large files over a 1 Gbit/s link between London and Sydney (RTT 250 ms) but sees only a few Mbit/s on one TCP connection. Explain the possible causes and suggest remedies. <span class="xm">[6]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
