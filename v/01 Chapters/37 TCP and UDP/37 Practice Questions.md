---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 37
page: "questions"
tags: ["oc/ch37", "oc/questions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 37"]]})
```

> [!tabs]
> [[37 Source Notes|Source]] [[37 Simple Notes|Simple]] [[37 Derivations|Proofs]] [[37 Flashcards|Flashcards]] **Questions** [[37 Exam Paper|Paper]] [[37 Definitions|Defs]] [[37 Equations|Eqns]] [[36 Practice Questions|◀ 36]] [[38 Practice Questions|38 ▶]]

# 37 · Practice Questions

> [!lede]
> 31 questions for chapter 37

> [!about]- How this page works
> 17 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 37})
```

> [!list]- Show all 31 questions as one long list (for searching or printing)
> ### Question 37-1
> Describe the three messages used to open a TCP connection. [3]
>
> > [!mine]- Mark scheme
> > - the client sends a SYN with its initial sequence number ✓
> > - the server replies with SYN and ACK, giving its own number and acknowledging the client's number plus one ✓
> > - the client sends an ACK for the server's number plus one ✓
>
>
> ### Question 37-2
> Compare flow control and congestion control in TCP. [4]
>
> > [!mine]- Mark scheme
> > - flow control stops the sender overflowing the receiver's buffer ✓
> > - it uses the receive window advertised by the receiver ✓
> > - congestion control stops senders overloading the network ✓
> > - it uses a congestion window that the sender adjusts from signs of loss ✓
>
>
> ### Question 37-3
> A connection has a window of 64000 bytes and an RTT of 100 ms on a 50 Mbit/s path. Calculate the maximum throughput in Mbit/s. [3]
>
> > [!mine]- Mark scheme
> > - 64000 bytes is 512000 bits ✓
> > - 512000 / 0.1 = 5120000 bit/s ✓
> > - this is 5.12 Mbit/s, below the path rate, so the window is the limit ✓
>
>
> ### Question 37-4
> Explain why a live voice call is usually sent over UDP. [3]
>
> > [!mine]- Mark scheme
> > - audio that arrives late is useless, so repeating lost packets does not help ✓
> > - TCP would hold back later data until the missing segment arrived, causing a pause ✓
> > - a small amount of loss can be hidden or tolerated ✓
>
>
> ### Question 37-5
> State what happens to `cwnd` and `ssthresh` when a TCP Reno timeout occurs. [2]
>
> > [!mine]- Mark scheme
> > - `ssthresh` is set to half of the current window ✓
> > - `cwnd` is reset to one segment and slow start begins again ✓
>
>
> ### Question 37-6
> Why does TCP use a three-way handshake and not a two-way one? [3]
>
> > [!mine]- Model answer
> > Each side must confirm that the other received its initial sequence number. With only two messages, the server would not know that its number had arrived.
>
>
> ### Question 37-7
> Why does DNS usually use UDP? [3]
>
> > [!mine]- Model answer
> > A lookup is one short request and one short reply, so a TCP handshake would add a round trip for little benefit, and the client can simply ask again.
>
>
> ### Question 37-8
> Why does AIMD lead to fair sharing? [3]
>
> > [!mine]- Model answer
> > Additive increase keeps the difference between two flows the same, while each multiplicative decrease halves it, so the shares converge.
>
>
> ### Question 37-9
> Why does the RTO include a variation term? [3]
>
> > [!mine]- Model answer
> > A path with variable delay needs a bigger margin above the average, otherwise ordinary slow packets would trigger needless retransmissions.
>
>
> ### Question 37-10
> Why is a loss found by timeout treated as more serious than three duplicate ACKs? [3]
>
> > [!mine]- Model answer
> > Duplicate ACKs show that later segments are still arriving, so the network is working. A timeout suggests that little or nothing is getting through.
>
>
> ### Question 37-11
> True or false? TCP preserves the boundaries between separate `send` calls. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** TCP is a stream of bytes. The program must mark its own message boundaries.
>
>
> ### Question 37-12
> True or false? The acknowledgement number is the last byte received. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It is the next byte expected, one more than the last byte received in order.
>
>
> ### Question 37-13
> True or false? Doubling the window always doubles the throughput. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Only while the window is below the bandwidth-delay product and there is no loss.
>
>
> ### Question 37-14
> True or false? Congestion avoidance adds about one segment per round trip. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** This is the additive increase part of AIMD.
>
>
> ### Question 37-15
> True or false? The side that closes a TCP connection first normally enters TIME_WAIT. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** It waits so that it can repeat the last ACK and let old segments expire.
>
>
> ### Question 37-16
> True or false? QUIC runs over UDP. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** It builds reliability, congestion control and encryption on top of UDP.
>
>
> ### Question 37-17
> True or false? Go-Back-N with 3-bit sequence numbers can use a window of 8. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** The limit is $2^3 - 1 = 7$. With 8, new and repeated packets look the same.
>
>
> ### Question 37-18
> A client opens a TCP connection with a SYN that has sequence number 3515. It then sends 1 segment with 600 bytes of data, followed by a FIN with no data. Everything arrives. What acknowledgement number does the server finally send? [2]
>
> > [!mine]- Worked answer
> > The SYN uses one number, so data starts at 3516.
> > Data bytes: 600 = 600.
> > The FIN uses one more number.
> > Next byte expected: 4117.
> > **Answer: $4{,}117$**
>
>
> ### Question 37-19
> A TCP sender sends 7 segments of 1000 bytes, the first with sequence number 4601. Segment number 3 is lost and the others arrive in order. The receiver keeps out-of-order data and sends one ACK for each segment that arrives. List the acknowledgement numbers it sends. [3]
>
> > [!mine]- Worked answer
> > Segments start at 4601, 5601, 6601, 7601, 8601, 9601, 10601.
> > Up to the loss, each ACK rises by 1000.
> > After the loss the receiver still wants byte 6601, so it repeats that number.
> > ACKs: 5601, 6601, 6601, 6601, 6601, 6601.
> > **Answer: $\texttt{5601,\ 6601,\ 6601,\ 6601,\ 6601,\ 6601}$**
>
>
> ### Question 37-20
> A path has a rate of 400 Mbit/s and a round-trip time of 20 ms. What window, in bytes, is needed to keep it full? (1 Mbit = 1000000 bits.) [2]
>
> > [!mine]- Worked answer
> > Bits in flight: 400 × 1000000 × 0.02 = 8000000 bits.
> > Divide by 8: 1000000 bytes.
> > **Answer: $1{,}000{,}000$**
>
>
> ### Question 37-21
> A TCP connection has a window of 500000 bytes and a round-trip time of 25 ms on a path whose slowest link is 100 Mbit/s. With no loss and no header overhead, what is its maximum throughput in Mbit/s? [3]
>
> > [!mine]- Worked answer
> > Window in bits: 500000 × 8 = 4000000.
> > Per round trip: 4000000 / 0.025 s = 160 Mbit/s.
> > The link allows 100 Mbit/s, so the link is the limit: 100 Mbit/s.
> > **Answer: $100\text{ Mbit/s}$**
>
>
> ### Question 37-22
> Packets of 1000 bytes are sent over a 2 Mbit/s link with a round-trip time of 30 ms, using stop-and-wait. The time to send ACKs is ignored and nothing is lost. What percentage of the time is the link busy? Use $U = N(L/R)/(RTT + L/R)$, up to 100%. [3]
>
> > [!mine]- Worked answer
> > Sending time: 8000 / 2000000 s = 4 ms.
> > U = 1 × 4 / (30 + 4).
> > As a percentage: 11.76.
> > **Answer: $11.76$**
>
>
> ### Question 37-23
> A TCP Reno connection starts with `cwnd` = 1 and `ssthresh` = 8 segments. In slow start `cwnd` doubles each round trip but does not go above `ssthresh`. After that it rises by 1 each round trip. At the end of round trip 6, a timeout occurs. List `cwnd` for round trips 1 to 10. (After duplicate ACKs, `cwnd` continues from the new `ssthresh`. After a timeout it restarts at 1.) [4]
>
> > [!mine]- Worked answer
> > Up to the loss: 1, 2, 4, 8, 9, 10.
> > The new `ssthresh` is 10 / 2 = 5, and `cwnd` becomes 1.
> > After the loss: 1, 2, 4, 5.
> > Full list: 1, 2, 4, 8, 9, 10, 1, 2, 4, 5.
> > **Answer: $\texttt{1,\ 2,\ 4,\ 8,\ 9,\ 10,\ 1,\ 2,\ 4,\ 5}$**
>
>
> ### Question 37-24
> A TCP sender has SRTT = 200 ms and RTTVAR = 8 ms. A new sample of 140 ms arrives. Update RTTVAR first with $\beta = 1/4$ (using the old SRTT), then SRTT with $\alpha = 1/8$. What is the new RTO = SRTT + 4 × RTTVAR in ms, ignoring any minimum? [3]
>
> > [!mine]- Worked answer
> > RTTVAR = 0.75 × 8 + 0.25 × 60 = 21 ms.
> > SRTT = 0.875 × 200 + 0.125 × 140 = 192.5 ms.
> > RTO = 192.5 + 4 × 21 = 276.5 ms.
> > **Answer: $276.5\text{ ms}$**
>
>
> ### Question 37-25
> A client opens a TCP connection with a SYN that has sequence number 2611. It then sends 3 segments with 1300, 400, 1100 bytes of data. Everything arrives. What acknowledgement number does the server finally send? [2]
>
> > [!mine]- Worked answer
> > The SYN uses one number, so data starts at 2612.
> > Data bytes: 1300 + 400 + 1100 = 2800.
> > Next byte expected: 5412.
> > **Answer: $5{,}412$**
>
>
> ### Question 37-26
> A TCP sender sends 5 segments of 200 bytes, the first with sequence number 5901. Segment number 4 is lost and the others arrive in order. The receiver keeps out-of-order data and sends one ACK for each segment that arrives. List the acknowledgement numbers it sends. [3]
>
> > [!mine]- Worked answer
> > Segments start at 5901, 6101, 6301, 6501, 6701.
> > Up to the loss, each ACK rises by 200.
> > After the loss the receiver still wants byte 6501, so it repeats that number.
> > ACKs: 6101, 6301, 6501, 6501.
> > **Answer: $\texttt{6101,\ 6301,\ 6501,\ 6501}$**
>
>
> ### Question 37-27
> A path has a rate of 10 Mbit/s and a round-trip time of 10 ms. What window, in bytes, is needed to keep it full? (1 Mbit = 1000000 bits.) [2]
>
> > [!mine]- Worked answer
> > Bits in flight: 10 × 1000000 × 0.01 = 100000 bits.
> > Divide by 8: 12500 bytes.
> > **Answer: $12{,}500$**
>
>
> ### Question 37-28
> A TCP connection has a window of 256000 bytes and a round-trip time of 100 ms on a path whose slowest link is 100 Mbit/s. With no loss and no header overhead, what is its maximum throughput in Mbit/s? [3]
>
> > [!mine]- Worked answer
> > Window in bits: 256000 × 8 = 2048000.
> > Per round trip: 2048000 / 0.1 s = 20.48 Mbit/s.
> > The link allows 100 Mbit/s, so the window is the limit: 20.48 Mbit/s.
> > **Answer: $20.48\text{ Mbit/s}$**
>
>
> ### Question 37-29
> Packets of 1000 bytes are sent over a 5 Mbit/s link with a round-trip time of 50 ms, using a sliding window of 4 packets. The time to send ACKs is ignored and nothing is lost. What percentage of the time is the link busy? Use $U = N(L/R)/(RTT + L/R)$, up to 100%. [3]
>
> > [!mine]- Worked answer
> > Sending time: 8000 / 5000000 s = 1.6 ms.
> > U = 4 × 1.6 / (50 + 1.6).
> > As a percentage: 12.4.
> > **Answer: $12.4$**
>
>
> ### Question 37-30
> A TCP Reno connection starts with `cwnd` = 1 and `ssthresh` = 16 segments. In slow start `cwnd` doubles each round trip but does not go above `ssthresh`. After that it rises by 1 each round trip. At the end of round trip 7, a timeout occurs. List `cwnd` for round trips 1 to 11. (After duplicate ACKs, `cwnd` continues from the new `ssthresh`. After a timeout it restarts at 1.) [4]
>
> > [!mine]- Worked answer
> > Up to the loss: 1, 2, 4, 8, 16, 17, 18.
> > The new `ssthresh` is 18 / 2 = 9, and `cwnd` becomes 1.
> > After the loss: 1, 2, 4, 8.
> > Full list: 1, 2, 4, 8, 16, 17, 18, 1, 2, 4, 8.
> > **Answer: $\texttt{1,\ 2,\ 4,\ 8,\ 16,\ 17,\ 18,\ 1,\ 2,\ 4,\ 8}$**
>
>
> ### Question 37-31
> A TCP sender has SRTT = 200 ms and RTTVAR = 10 ms. A new sample of 180 ms arrives. Update RTTVAR first with $\beta = 1/4$ (using the old SRTT), then SRTT with $\alpha = 1/8$. What is the new RTO = SRTT + 4 × RTTVAR in ms, ignoring any minimum? [3]
>
> > [!mine]- Worked answer
> > RTTVAR = 0.75 × 10 + 0.25 × 20 = 12.5 ms.
> > SRTT = 0.875 × 200 + 0.125 × 180 = 197.5 ms.
> > RTO = 197.5 + 4 × 12.5 = 247.5 ms.
> > **Answer: $247.5\text{ ms}$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
