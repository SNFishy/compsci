---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 15
page: "questions"
tags: ["oc/ch15", "oc/questions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 15"]]})
```

> [!tabs]
> [[15 Source Notes|Source]] [[15 Simple Notes|Simple]] [[15 Derivations|Proofs]] [[15 Flashcards|Flashcards]] **Questions** [[15 Exam Paper|Paper]] [[15 Definitions|Defs]] [[15 Equations|Eqns]] [[14 Practice Questions|◀ 14]] [[16 Practice Questions|16 ▶]]

# 15 · Practice Questions

> [!lede]
> 31 questions for chapter 15

> [!about]- How this page works
> 18 written questions (short answers, proofs, explain-why, true or false) and 13 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 15})
```

> [!list]- Show all 31 questions as one long list (for searching or printing)
> ### Question 15-1
> Describe the role of each layer of the TCP/IP stack when a web page is requested. [4]
>
> > [!mine]- Mark scheme
> > - the application layer creates the HTTP request ✓
> > - the transport layer splits it into numbered segments and adds port numbers ✓
> > - the network layer adds the source and destination IP addresses ✓
> > - the link layer adds MAC addresses and sends frames over the physical link ✓
>
>
> ### Question 15-2
> Compare packet switching with circuit switching. [4]
>
> > [!mine]- Mark scheme
> > - in packet switching data is split into packets that may take different routes ✓
> > - in circuit switching one dedicated path is used ✓
> > - packet switching shares links, so it uses capacity more efficiently ✓
> > - circuit switching gives a steady delay with data in order, while packets may need reordering ✓
>
>
> ### Question 15-3
> Explain how a computer decides whether another device is on the same subnet. [3]
>
> > [!mine]- Mark scheme
> > - it ANDs its own IP address with the subnet mask ✓
> > - it ANDs the other IP address with the subnet mask ✓
> > - if the results match they are on the same subnet, otherwise the packet goes to the router ✓
>
>
> ### Question 15-4
> Describe how CSMA/CA with RTS/CTS sends data on a wireless network. [4]
>
> > [!mine]- Mark scheme
> > - the device listens to check whether the channel is busy ✓
> > - if it is busy the device waits for a random time ✓
> > - when it is free it sends a Request to Send and waits for a Clear to Send ✓
> > - it sends the data and waits for an acknowledgement ✓
>
>
> ### Question 15-5
> State three differences between IPv4 and IPv6 or reasons for the change. [3]
>
> > [!mine]- Mark scheme
> > - IPv4 uses 32 bits and IPv6 uses 128 bits ✓
> > - IPv4 is written in decimal and IPv6 in hexadecimal ✓
> > - IPv6 was introduced because IPv4 does not have enough addresses ✓
>
>
> ### Question 15-6
> Why are network protocols split into layers? [2]
>
> > [!mine]- Model answer
> > Each layer has one job and a fixed interface to its neighbours. A layer can be changed or replaced without rewriting the others.
>
>
> ### Question 15-7
> Why do packets need sequence numbers? [3]
>
> > [!mine]- Model answer
> > Packets can take different routes and arrive out of order or be lost. The numbers let the receiver put them in order and notice a missing one.
>
>
> ### Question 15-8
> Why does Wi-Fi use collision avoidance rather than collision detection? [2]
>
> > [!mine]- Model answer
> > A wireless device cannot reliably hear another signal while it is sending, because its own signal is much stronger. It also may not hear hidden nodes.
>
>
> ### Question 15-9
> Why is NAT useful? [2]
>
> > [!mine]- Model answer
> > Many devices with private addresses can share one public IPv4 address. This helps because there are not enough IPv4 addresses for every device.
>
>
> ### Question 15-10
> Why must form data be checked on the server even if JavaScript has already checked it? [2]
>
> > [!mine]- Model answer
> > Code in the browser can be switched off or changed by the user. Only the server check can be trusted to protect the database.
>
>
> ### Question 15-11
> True or false? A star network fails completely if one cable to a computer breaks. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Only that computer is cut off. A failure of the central switch would stop the network.
>
>
> ### Question 15-12
> True or false? Packets from one message can arrive in a different order from the order they were sent. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** They can take different routes.
>
>
> ### Question 15-13
> True or false? A subnet mask of 255.255.255.192 leaves 6 bits for hosts. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** 192 is 11000000, which has six 0s.
>
>
> ### Question 15-14
> True or false? UDP guarantees that every packet arrives. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** UDP does not acknowledge or resend. TCP does.
>
>
> ### Question 15-15
> True or false? The World Wide Web is another name for the internet. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** The web is a set of linked pages, one of the services that use the internet.
>
>
> ### Question 15-16
> True or false? A baud rate can be lower than the bit rate. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** This happens when each signal change carries more than one bit.
>
>
> ### Question 15-17
> True or false? Private IP addresses are routed on the public internet. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** They are only used inside local networks, so NAT is needed.
>
>
> ### Question 15-18
> True or false? Circuit switching reserves its path even when no data is being sent. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** The path is dedicated for the whole communication.
>
>
> ### Question 15-19
> A device has IP address 10.222.121.221 and subnet mask 255.255.255.192. What is its network identifier (network address)? [3]
>
> > [!mine]- Worked answer
> > Do a bitwise AND of the address and the mask. A mask byte of 255 keeps the byte and 0 clears it.
> > Byte 4: 221 is 11011101 and 192 is 11000000. AND gives 11000000 = 192.
> > The network identifier is 10.222.121.192.
> > **Answer: $\texttt{10.222.121.192}$**
>
>
> ### Question 15-20
> An IPv4 subnet uses the subnet mask 255.255.128.0. How many addresses can be given to devices? The network and broadcast addresses cannot be used. [3]
>
> > [!mine]- Worked answer
> > There are 17 network bits, so 32 - 17 = 15 host bits.
> > $2^{15} = 32768$ addresses in all.
> > Subtract 2: 32766.
> > **Answer: $32{,}766$**
>
>
> ### Question 15-21
> What is the broadcast address of the subnet that contains 172.27.222.129 with mask 255.255.240.0? The broadcast address has every host bit set to 1. [3]
>
> > [!mine]- Worked answer
> > Byte 3: 222 is 11011110 and 240 is 11110000. AND gives 11010000 = 208.
> > The network address is 172.27.208.0.
> > There are 12 host bits. Set them all to 1.
> > The broadcast address is 172.27.223.255.
> > **Answer: $\texttt{172.27.223.255}$**
>
>
> ### Question 15-22
> How many seconds does it take to send a 34 MB file over a 80 Mbit/s link? Use 1 MB = 1,000,000 bytes and 1 Mbit = 1,000,000 bits, and ignore latency and overheads. [2]
>
> > [!mine]- Worked answer
> > 34 MB × 8 = 272 Mbit.
> > Time = 272 ÷ 80.
> > The time is 3.4 s.
> > **Answer: $3.4\text{ s}$**
>
>
> ### Question 15-23
> A link has a bit rate of 4800 bits per second and a baud rate of 1200. How many different signal levels does it use? [2]
>
> > [!mine]- Worked answer
> > Bits per signal change: 4800 ÷ 1200 = 4.
> > The number of levels is $2^4 = 16$.
> > **Answer: $16$**
>
>
> ### Question 15-24
> A 36,155-byte message is split into packets. Each holds at most 1400 bytes of data and has a 40-byte header. How many bytes are sent in total? [3]
>
> > [!mine]- Worked answer
> > Number of packets: 36155 ÷ 1400, rounded up, is 26.
> > Headers: 26 × 40 = 1040 bytes.
> > Total: 36155 + 1040 = 37195 bytes.
> > **Answer: $37{,}195$**
>
>
> ### Question 15-25
> A client at 192.168.193.228 uses client port 63362 to connect to a server that offers SSH on its well-known port. What is the destination port number in the client's segments? [1]
>
> > [!mine]- Worked answer
> > The client port is temporary and identifies the client program.
> > The destination is the server's well-known port.
> > SSH uses port 22.
> > **Answer: $22$**
>
>
> ### Question 15-26
> Page A is linked to by T1 (PageRank 1.5, 3 outgoing links), T2 (PageRank 1.2, 2 outgoing links), T3 (PageRank 1.5, 1 outgoing link). Use $PR(A) = (1 - d) + d \sum PR(T_i)/C(T_i)$ with $d = 0.85$ to find the PageRank of A to 3 significant figures. [3]
>
> > [!mine]- Worked answer
> > Sum of the shares: 1.5 ÷ 3 + 1.2 ÷ 2 + 1.5 ÷ 1 = 2.6000.
> > PR(A) = 0.15 + 0.85 × 2.6000.
> > PR(A) = 2.36.
> > **Answer: $2.36$**
>
>
> ### Question 15-27
> A device has IP address 192.168.79.66 and subnet mask 255.255.248.0. What is its network identifier (network address)? [3]
>
> > [!mine]- Worked answer
> > Do a bitwise AND of the address and the mask. A mask byte of 255 keeps the byte and 0 clears it.
> > Byte 3: 79 is 01001111 and 248 is 11111000. AND gives 01001000 = 72.
> > The network identifier is 192.168.72.0.
> > **Answer: $\texttt{192.168.72.0}$**
>
>
> ### Question 15-28
> An IPv4 subnet uses a /19 prefix. How many addresses can be given to devices? The network and broadcast addresses cannot be used. [3]
>
> > [!mine]- Worked answer
> > There are 19 network bits, so 32 - 19 = 13 host bits.
> > $2^{13} = 8192$ addresses in all.
> > Subtract 2: 8190.
> > **Answer: $8{,}190$**
>
>
> ### Question 15-29
> What is the broadcast address of the subnet that contains 192.168.14.186 with mask 255.255.255.192? The broadcast address has every host bit set to 1. [3]
>
> > [!mine]- Worked answer
> > Byte 4: 186 is 10111010 and 192 is 11000000. AND gives 10000000 = 128.
> > The network address is 192.168.14.128.
> > There are 6 host bits. Set them all to 1.
> > The broadcast address is 192.168.14.191.
> > **Answer: $\texttt{192.168.14.191}$**
>
>
> ### Question 15-30
> How many seconds does it take to send a 69 MB file over a 4 Mbit/s link? Use 1 MB = 1,000,000 bytes and 1 Mbit = 1,000,000 bits, and ignore latency and overheads. [2]
>
> > [!mine]- Worked answer
> > 69 MB × 8 = 552 Mbit.
> > Time = 552 ÷ 4.
> > The time is 138 s.
> > **Answer: $138\text{ s}$**
>
>
> ### Question 15-31
> A link has a bit rate of 30000 bits per second and a baud rate of 5000. How many different signal levels does it use? [2]
>
> > [!mine]- Worked answer
> > Bits per signal change: 30000 ÷ 5000 = 6.
> > The number of levels is $2^6 = 64$.
> > **Answer: $64$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
