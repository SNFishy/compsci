---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 37
page: "flashcards"
tags: ["oc/ch37", "oc/flashcards"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 37"]]})
```

> [!tabs]
> [[37 Source Notes|Source]] [[37 Simple Notes|Simple]] [[37 Derivations|Proofs]] **Flashcards** [[37 Practice Questions|Questions]] [[37 Exam Paper|Paper]] [[37 Definitions|Defs]] [[37 Equations|Eqns]] [[36 Flashcards|◀ 36]] [[38 Flashcards|38 ▶]]

# 37 · Flashcards

> [!lede]
> 86 flashcards for chapter 37. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch37/definitions
Define: Port number::A 16-bit number that identifies which program on a host should receive the data.
Define: UDP::A connectionless transport protocol that sends separate datagrams with no guarantee of delivery or order.
Define: Sequence number::The number of the first data byte carried by a TCP segment.
Define: Acknowledgement number::The number of the next byte the receiver expects, confirming all earlier bytes.
Define: Three-way handshake::The SYN, SYN with ACK, and ACK exchange that opens a TCP connection.
Define: Sliding window::A scheme that allows several unacknowledged packets to be in flight at once.
Define: Bandwidth-delay product::The link rate times the round-trip time, which is the amount of data needed to fill the path.
Define: Flow control::Limiting the sender so that it does not overflow the receiver's buffer.
Define: Congestion control::Limiting the sender so that it does not overload the network.
Define: Slow start::The phase in which the congestion window doubles every round trip.
Define: AIMD::Additive increase and multiplicative decrease of the congestion window.
Define: Retransmission timeout::How long a sender waits for an acknowledgement before sending a segment again.
Define: Go-Back-N::A window protocol that repeats the lost packet and all packets sent after it.
Define: Selective Repeat::A window protocol that buffers out-of-order packets and repeats only those that were lost.

## Name the term
#flashcards/oc/ch37/terms
Which term means: A 16-bit number that identifies which program on a host should receive the data.::Port number
Which term means: A connectionless transport protocol that sends separate datagrams with no guarantee of delivery or order.::UDP
Which term means: The number of the first data byte carried by a TCP segment.::Sequence number
Which term means: The number of the next byte the receiver expects, confirming all earlier bytes.::Acknowledgement number
Which term means: The SYN, SYN with ACK, and ACK exchange that opens a TCP connection.::Three-way handshake
Which term means: A scheme that allows several unacknowledged packets to be in flight at once.::Sliding window
Which term means: The link rate times the round-trip time, which is the amount of data needed to fill the path.::Bandwidth-delay product
Which term means: Limiting the sender so that it does not overflow the receiver's buffer.::Flow control
Which term means: Limiting the sender so that it does not overload the network.::Congestion control
Which term means: The phase in which the congestion window doubles every round trip.::Slow start
Which term means: Additive increase and multiplicative decrease of the congestion window.::AIMD
Which term means: How long a sender waits for an acknowledgement before sending a segment again.::Retransmission timeout
Which term means: A window protocol that repeats the lost packet and all packets sent after it.::Go-Back-N
Which term means: A window protocol that buffers out-of-order packets and repeats only those that were lost.::Selective Repeat

## Equations
#flashcards/oc/ch37/equations
State the formula for: Window-limited throughput::$T = \min\left(R, \frac{W}{RTT}\right)$
In $T = \min\left(R, \frac{W}{RTT}\right)$, what does each symbol mean?::$T$ = throughput, $R$ = bottleneck rate, $W$ = window size, $RTT$ = round-trip time
When do you use: Window-limited throughput?::Use when a sender is limited by its window. Keep bits and bytes consistent.
State the formula for: Bandwidth-delay product::$BDP = R \times RTT$
In $BDP = R \times RTT$, what does each symbol mean?::$BDP$ = bits in flight on a full path, $R$ = rate in bits per second, $RTT$ = round-trip time in seconds
When do you use: Bandwidth-delay product?::Use for finding the smallest window that keeps a link busy. Divide by 8 for bytes.
State the formula for: Utilisation of a sliding window::$U = \min\left(1, \frac{N \cdot L/R}{RTT + L/R}\right)$
In $U = \min\left(1, \frac{N \cdot L/R}{RTT + L/R}\right)$, what does each symbol mean?::$U$ = fraction of time the link is busy, $N$ = window in packets, $L$ = packet size in bits, $R$ = link rate
When do you use: Utilisation of a sliding window?::Use when packets have a fixed size. Stop-and-wait is the case $N = 1$.
State the formula for: Retransmission timeout::$RTO = SRTT + 4 \cdot RTTVAR$
In $RTO = SRTT + 4 \cdot RTTVAR$, what does each symbol mean?::$SRTT$ = smoothed round-trip time, $RTTVAR$ = smoothed variation
When do you use: Retransmission timeout?::Use after updating both averages with the newest sample.
State the formula for: Throughput under random loss::$T \approx \frac{MSS}{RTT} \sqrt{\frac{3}{2p}}$
In $T \approx \frac{MSS}{RTT} \sqrt{\frac{3}{2p}}$, what does each symbol mean?::$MSS$ = segment size, $p$ = fraction of packets lost
When do you use: Throughput under random loss?::Use for a rough estimate of a long Reno-style connection with a small loss rate.

## Key facts
#flashcards/oc/ch37/facts
How long is a UDP header?::8 bytes.
What four values identify a TCP connection?::Source address, source port, destination address and destination port.
What does ACK 3001 mean?::All bytes up to 3000 have arrived and byte 3001 is expected next.
Which control flags consume a sequence number?::SYN and FIN, one each.
What happens to `cwnd` in slow start?::It doubles every round trip.
What does TCP Reno do on three duplicate ACKs?::Retransmits, sets `ssthresh` to half of `cwnd`, and continues from the halved window.
What does TCP do on a timeout?::Sets `ssthresh` to half of `cwnd` and restarts slow start from a window of one segment.
What limits the amount of unacknowledged data a TCP sender may have?::The smaller of the congestion window and the receive window.
Largest Selective Repeat window with k-bit sequence numbers?::$2^{k-1}$ packets.
What is Karn's rule?::Do not take a round-trip sample from a segment that was retransmitted.

## Explain why
#flashcards/oc/ch37/why
Why does TCP use a three-way handshake and not a two-way one?::Each side must confirm that the other received its initial sequence number. With only two messages, the server would not know that its number had arrived.
Why does DNS usually use UDP?::A lookup is one short request and one short reply, so a TCP handshake would add a round trip for little benefit, and the client can simply ask again.
Why does AIMD lead to fair sharing?::Additive increase keeps the difference between two flows the same, while each multiplicative decrease halves it, so the shares converge.
Why does the RTO include a variation term?::A path with variable delay needs a bigger margin above the average, otherwise ordinary slow packets would trigger needless retransmissions.
Why is a loss found by timeout treated as more serious than three duplicate ACKs?::Duplicate ACKs show that later segments are still arriving, so the network is working. A timeout suggests that little or nothing is getting through.

## True or false
#flashcards/oc/ch37/truefalse
True or false: TCP preserves the boundaries between separate `send` calls.::False. TCP is a stream of bytes. The program must mark its own message boundaries.
True or false: The acknowledgement number is the last byte received.::False. It is the next byte expected, one more than the last byte received in order.
True or false: Doubling the window always doubles the throughput.::False. Only while the window is below the bandwidth-delay product and there is no loss.
True or false: Congestion avoidance adds about one segment per round trip.::True. This is the additive increase part of AIMD.
True or false: The side that closes a TCP connection first normally enters TIME_WAIT.::True. It waits so that it can repeat the last ACK and let old segments expire.
True or false: QUIC runs over UDP.::True. It builds reliability, congestion control and encryption on top of UDP.
True or false: Go-Back-N with 3-bit sequence numbers can use a window of 8.::False. The limit is $2^3 - 1 = 7$. With 8, new and repeated packets look the same.

## Quick questions
#flashcards/oc/ch37/mcq
A client sends SYN with sequence number 500. What acknowledgement number does the server return?::501 (The SYN uses one sequence number, so byte 501 is expected next.)
A path has a rate of 1 Gbit/s and an RTT of 20 ms. What is the bandwidth-delay product?::2.5 MB ($10^9 \times 0.02 = 2 \times 10^7$ bits, which is 2.5 million bytes.)
Which of these does UDP provide?::A checksum over the datagram (UDP adds only ports, a length and a checksum.)
A receiver's buffer is full. Which mechanism stops the sender?::Flow control (The receiver advertises a window of zero.)
In slow start with `cwnd` = 4 segments and no loss, what is `cwnd` after two more round trips, well below the threshold?::16 (It doubles twice: 4, 8, 16.)
Which protocol requires the receiver to buffer packets that arrive out of order?::Selective Repeat (Go-Back-N simply discards out-of-order packets.)
What does a TCP sender conclude from three duplicate ACKs?::A segment was probably lost, but later segments are arriving (Each later segment that arrives causes another ACK for the same missing byte.)
A program calls `send` twice on a TCP socket, with 100 bytes each time. What may one `recv` at the other end return?::Any number of bytes from 1 to 200 (TCP is a byte stream and keeps no message boundaries.)

## Cause and effect
#flashcards/oc/ch37/cause
What does this lead to: The window is smaller than the bandwidth-delay product?::The sender sits idle for part of each round trip and the link is not filled.
What does this lead to: A segment is lost but later ones arrive?::The receiver sends duplicate ACKs for the missing byte.
What does this lead to: The retransmission timeout is set too short?::Segments are sent again although they were only delayed.
What does this lead to: The receiving program stops reading?::The advertised window shrinks to zero and the sender pauses.
What does this lead to: A retransmission timeout occurs?::`cwnd` falls to one segment and slow start begins again.
What does this lead to: Every ACK is lost in Selective Repeat with too large a window?::The receiver may accept a repeated old packet as new data.

## Common mistakes
#flashcards/oc/ch37/mistakes
What is wrong with: "TCP sends messages."::TCP sends a stream of bytes, and one `recv` may return part of a message or several joined together.
What is wrong with: "Slow start means that the window grows slowly."::It starts small but doubles every round trip, which is exponential growth.
What is wrong with: "An ACK for 2000 means that byte 2000 has arrived."::It means that every byte before 2000 has arrived and byte 2000 is wanted next.
What is wrong with: "Throughput is window divided by RTT whatever the link."::It is also limited by the bottleneck rate and by loss.
What is wrong with: "Flow control and congestion control are the same thing."::Flow control protects the receiver's buffer. Congestion control protects the network in between.

## Sequences
#flashcards/oc/ch37/order
Put in order: Opening a connection and sending one request::Client sends SYN with its initial sequence number → Server replies with SYN and ACK → Client sends ACK for the server's number → Client sends the request data → Server acknowledges the request data
Put in order: Fast retransmit in TCP Reno::One segment is lost in the network → Later segments arrive out of order → The receiver repeats the same acknowledgement → The sender counts three duplicate ACKs → The sender retransmits the missing segment without waiting for the timeout → The sender continues with a halved window

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
