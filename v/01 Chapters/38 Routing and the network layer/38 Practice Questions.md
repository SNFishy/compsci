---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 38
page: "questions"
tags: ["oc/ch38", "oc/questions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 38"]]})
```

> [!tabs]
> [[38 Source Notes|Source]] [[38 Simple Notes|Simple]] [[38 Derivations|Proofs]] [[38 Flashcards|Flashcards]] **Questions** [[38 Exam Paper|Paper]] [[38 Definitions|Defs]] [[38 Equations|Eqns]] [[37 Practice Questions|◀ 37]] [[39 Practice Questions|39 ▶]]

# 38 · Practice Questions

> [!lede]
> 30 questions for chapter 38

> [!about]- How this page works
> 16 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 38})
```

> [!list]- Show all 30 questions as one long list (for searching or printing)
> ### Question 38-1
> State the network address, the broadcast address and the number of usable hosts for the subnet containing 192.168.10.77/26. [3]
>
> > [!mine]- Mark scheme
> > - network 192.168.10.64 ✓
> > - broadcast 192.168.10.127 ✓
> > - 62 usable hosts ✓
>
>
> ### Question 38-2
> Compare distance vector and link state routing. [4]
>
> > [!mine]- Mark scheme
> > - distance vector routers know only their neighbours' distances, while link state routers know the whole topology ✓
> > - distance vector sends its table to neighbours only, while link state floods its own link costs to all routers ✓
> > - distance vector uses the Bellman-Ford equation, while link state uses Dijkstra's algorithm ✓
> > - distance vector can be slow to converge after a failure, while link state converges quickly ✓
>
>
> ### Question 38-3
> Explain how NAT allows several home computers to share one public address. [3]
>
> > [!mine]- Mark scheme
> > - the router replaces the private source address with its public address ✓
> > - it gives each connection its own public port and records the mapping in a table ✓
> > - replies are matched by port and rewritten to the private address and port ✓
>
>
> ### Question 38-4
> Describe how a router chooses between several matching entries in its forwarding table. [2]
>
> > [!mine]- Mark scheme
> > - it finds all the prefixes that match the destination address ✓
> > - it uses the one with the longest prefix, the most specific ✓
>
>
> ### Question 38-5
> Why is the longest matching prefix chosen? [2]
>
> > [!mine]- Model answer
> > It is the most specific information about the destination, so exceptions can be carved out of a large aggregated block.
>
>
> ### Question 38-6
> Why must an IPv4 router recalculate the header checksum? [3]
>
> > [!mine]- Model answer
> > The TTL changes at every hop, and the checksum covers the header, so the old value would be wrong.
>
>
> ### Question 38-7
> Why can the double colon appear only once in an IPv6 address? [2]
>
> > [!mine]- Model answer
> > It stands for an unknown number of zero groups. With two of them, the reader could not tell how many groups belong to each.
>
>
> ### Question 38-8
> Why does count to infinity happen? [3]
>
> > [!mine]- Model answer
> > A router accepts a neighbour's distance without knowing that the neighbour's route goes back through itself, so the two raise their estimates in turn.
>
>
> ### Question 38-9
> Why does BGP not simply choose the shortest path? [2]
>
> > [!mine]- Model answer
> > Autonomous systems are separate organisations, and their choices depend on contracts, cost and trust, so policy comes before length.
>
>
> ### Question 38-10
> True or false? A /20 block contains more addresses than a /24 block. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** It holds $2^{12} = 4096$ addresses, compared with 256.
>
>
> ### Question 38-11
> True or false? Fragments are put back together by the next router. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Only the destination host reassembles them.
>
>
> ### Question 38-12
> True or false? In a distance vector protocol every router knows the whole topology. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It knows only the distances its neighbours report.
>
>
> ### Question 38-13
> True or false? The default route matches every destination. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** It has a prefix of length zero, so it loses to any other match.
>
>
> ### Question 38-14
> True or false? Split horizon removes every possible count to infinity. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It fixes loops between two routers, but not all loops of three or more.
>
>
> ### Question 38-15
> True or false? IPv6 headers have no checksum. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Link and transport layers already check for errors, so routers save the work.
>
>
> ### Question 38-16
> True or false? Private addresses such as 10.0.0.5 can be used by many separate networks at once. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** They are never routed on the public internet, so reuse causes no clash.
>
>
> ### Question 38-17
> A host has the address 10.193.73.65/19. What is the broadcast address of its subnet? [2]
>
> > [!mine]- Worked answer
> > The prefix ends in byte 3, where blocks step by 32.
> > The multiple of 32 at or below 73 is 64, so the network is 10.193.64.0.
> > The next network starts 8192 addresses later, and the broadcast address is one before that.
> > The broadcast address is 10.193.95.255.
> > **Answer: $\texttt{10.193.95.255}$**
>
>
> ### Question 38-18
> A subnet must hold 1500 hosts. What is the longest prefix length that has room for them? Give just the number after the slash. [2]
>
> > [!mine]- Worked answer
> > 10 host bits give 1022 hosts, which is too few.
> > 11 host bits give 2046 hosts, which is enough.
> > Prefix length: 32 - 11 = 21.
> > **Answer: $21$**
>
>
> ### Question 38-19
> A forwarding table has these rows: 0.0.0.0/0 to B; 192.105.69.0/24 to A; 192.105.64.0/20 to C; 192.105.0.0/16 to G; 192.0.0.0/8 to D. To which output is a packet for 192.105.67.233 sent? [2]
>
> > [!mine]- Worked answer
> > Matching rows: 192.0.0.0/8, 192.105.0.0/16, 192.105.64.0/20, 0.0.0.0/0.
> > The longest matching prefix is /20.
> > The packet goes to C.
> > **Answer: $\text{C}$**
>
>
> ### Question 38-20
> An IPv4 packet of 2800 bytes, including a 20-byte header, must cross a link with an MTU of 800 bytes. Every fragment also has a 20-byte header. All fragments except the last are as large as possible. How many bytes of data are in the last fragment? [3]
>
> > [!mine]- Worked answer
> > Data: 2800 - 20 = 2780 bytes.
> > Largest data per fragment: 800 - 20 = 780, rounded down to a multiple of 8, gives 776 bytes.
> > 4 fragments are needed, and the first 3 carry 2328 bytes.
> > The last carries 2780 - 2328 = 452 bytes.
> > **Answer: $452$**
>
>
> ### Question 38-21
> Router X has neighbours A (link cost 2), B (link cost 5), C (link cost 5). Their advertised distances to network Z are A: 2, B: 13, C: 11. Which neighbour does X choose as its next hop to Z? [2]
>
> > [!mine]- Worked answer
> > Through A: 2 + 2 = 4.
> > Through B: 5 + 13 = 18.
> > Through C: 5 + 11 = 16.
> > The smallest is 4, so the next hop is A.
> > **Answer: $\text{A}$**
>
>
> ### Question 38-22
> A link state router A has this map (undirected links with costs): A-B 2, A-D 6, A-E 11, B-C 10, B-E 1, C-D 3. What is the least cost from A to C? [3]
>
> > [!mine]- Worked answer
> > Run Dijkstra's algorithm from A.
> > A is final at distance 0.
> > B is final at distance 2.
> > E is final at distance 3.
> > D is final at distance 6.
> > C is final at distance 9.
> > The least cost to C is 9.
> > **Answer: $9$**
>
>
> ### Question 38-23
> A host has the address 10.234.70.55/27. What is the network address of its subnet? [2]
>
> > [!mine]- Worked answer
> > The prefix ends in byte 4, where blocks step by 32.
> > The multiple of 32 at or below 55 is 32, so the network is 10.234.70.32.
> > The network address is 10.234.70.32.
> > **Answer: $\texttt{10.234.70.32}$**
>
>
> ### Question 38-24
> How many usable host addresses are there in the subnet 172.22.51.32/28? (Leave out the network and broadcast addresses.) [2]
>
> > [!mine]- Worked answer
> > Host bits: 32 - 28 = 4.
> > $2^{4} - 2$ = 14.
> > **Answer: $14$**
>
>
> ### Question 38-25
> A forwarding table has these rows: 192.7.0.0/16 to G; 192.7.70.0/24 to D; 192.7.64.0/19 to F; 0.0.0.0/0 to C; 192.0.0.0/8 to A. To which output is a packet for 192.7.77.70 sent? [2]
>
> > [!mine]- Worked answer
> > Matching rows: 192.0.0.0/8, 192.7.0.0/16, 192.7.64.0/19, 0.0.0.0/0.
> > The longest matching prefix is /19.
> > The packet goes to F.
> > **Answer: $\text{F}$**
>
>
> ### Question 38-26
> An IPv4 packet of 1500 bytes, including a 20-byte header, must cross a link with an MTU of 576 bytes. Every fragment also has a 20-byte header. All fragments except the last are as large as possible. List the values of the fragment offset field, in units of 8 bytes. [3]
>
> > [!mine]- Worked answer
> > Data: 1500 - 20 = 1480 bytes.
> > Largest data per fragment: 576 - 20 = 556, rounded down to a multiple of 8, gives 552 bytes.
> > Each offset rises by 552 / 8 = 69.
> > Offsets: 0, 69, 138.
> > **Answer: $\texttt{0,\ 69,\ 138}$**
>
>
> ### Question 38-27
> Router X has neighbours A (link cost 8), B (link cost 6), C (link cost 9), D (link cost 2). Their advertised distances to network Z are A: 10, B: 14, C: 14, D: 8. Which neighbour does X choose as its next hop to Z? [2]
>
> > [!mine]- Worked answer
> > Through A: 8 + 10 = 18.
> > Through B: 6 + 14 = 20.
> > Through C: 9 + 14 = 23.
> > Through D: 2 + 8 = 10.
> > The smallest is 10, so the next hop is D.
> > **Answer: $\text{D}$**
>
>
> ### Question 38-28
> A link state router A has this map (undirected links with costs): A-B 7, A-C 11, B-C 6, B-D 8, B-E 11. It runs Dijkstra's algorithm from itself. List all the routers in the order their distances become final, starting with A. [3]
>
> > [!mine]- Worked answer
> > At each step take the router with the smallest tentative distance.
> > A is final at distance 0.
> > B is final at distance 7.
> > C is final at distance 11.
> > D is final at distance 15.
> > E is final at distance 18.
> > Order: A, B, C, D, E.
> > **Answer: $\texttt{A,\ B,\ C,\ D,\ E}$**
>
>
> ### Question 38-29
> A host has the address 172.31.77.69/21. What is the broadcast address of its subnet? [2]
>
> > [!mine]- Worked answer
> > The prefix ends in byte 3, where blocks step by 8.
> > The multiple of 8 at or below 77 is 72, so the network is 172.31.72.0.
> > The next network starts 2048 addresses later, and the broadcast address is one before that.
> > The broadcast address is 172.31.79.255.
> > **Answer: $\texttt{172.31.79.255}$**
>
>
> ### Question 38-30
> A subnet must hold 500 hosts. What is the longest prefix length that has room for them? Give just the number after the slash. [2]
>
> > [!mine]- Worked answer
> > 8 host bits give 254 hosts, which is too few.
> > 9 host bits give 510 hosts, which is enough.
> > Prefix length: 32 - 9 = 23.
> > **Answer: $23$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
