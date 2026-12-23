---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 37
page: "source"
tags: ["oc/ch37", "oc/source"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 37"]]})
```

> [!tabs]
> **Source** [[37 Simple Notes|Simple]] [[37 Derivations|Proofs]] [[37 Flashcards|Flashcards]] [[37 Practice Questions|Questions]] [[37 Exam Paper|Paper]] [[37 Definitions|Defs]] [[37 Equations|Eqns]] [[36 Source Notes|◀ 36]] [[38 Source Notes|38 ▶]]

# 37 · TCP and UDP

> [!lede]
> The full notes for chapter 37, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 37 · Source Notes
> Written for this site from read alongside *An Introduction to Computer Networks* (Dordal), with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 37, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 37})
```

## Contents
[[#37.1 Ports, sockets and UDP|37.1]] · [[#37.2 TCP connections and sequence numbers|37.2]] · [[#37.3 Reliable delivery and sliding windows|37.3]] · [[#37.4 Throughput and flow control|37.4]] · [[#37.5 Congestion control|37.5]] · [[#37.6 Timeouts and round-trip estimation|37.6]]

## 37.1 Ports, sockets and UDP

> [!sec]- Read 37.1
> The network layer moves packets between hosts. The transport layer delivers data to the right program on a host, using 16-bit **port numbers**. Sorting incoming data to the right socket is called **demultiplexing**. A UDP socket is identified by its local address and port. A TCP connection is identified by four values: source address, source port, destination address and destination port. That is how one web server on port 443 can hold thousands of connections at once.
>
> **UDP** adds very little to IP. Its header is 8 bytes: source port, destination port, length and checksum. There is no connection, no acknowledgement, no ordering and no rate control. A datagram arrives whole, or not at all, and it may arrive twice or out of order. In return there is no set-up delay and no state to keep.
>
> | | UDP | TCP |
> |---|---|---|
> | Unit | Message (datagram) | Byte stream, no message boundaries |
> | Set-up | None | Three-way handshake |
> | Delivery | May be lost, repeated or reordered | Reliable and in order |
> | Header | 8 bytes | 20 to 60 bytes |
> | Typical uses | DNS, live audio and video, games | Web, email, file transfer |
>
> UDP suits data that is useless if late, and exchanges of one request and one reply. It is also the base for new transports. **QUIC**, which carries HTTP/3, runs over UDP and provides its own reliability, congestion control and encryption.
>
> A TCP receiver may get the bytes of two `send` calls in one `recv`, or one `send` in pieces. Programs must mark message boundaries themselves, for example with a length prefix.


## 37.2 TCP connections and sequence numbers

> [!sec]- Read 37.2
> TCP numbers every byte of the stream. The **sequence number** in a segment is the number of its first data byte. The **acknowledgement number** is the next byte the receiver expects, so it is cumulative: ACK 5000 means that every byte up to 4999 has arrived.
>
> A connection opens with the **three-way handshake**. The client sends SYN with a random initial sequence number $x$. The server replies with SYN and ACK, its own number $y$, and acknowledgement $x+1$. The client sends ACK $y+1$. A SYN uses up one sequence number even though it carries no data, and so does a FIN.
>
> > [!example] Numbers in a short exchange
> > The client's initial number is 1000 and the server's is 7000.
> > Client to server: SYN, seq 1000.
> > Server to client: SYN and ACK, seq 7000, ack 1001.
> > Client to server: ACK, seq 1001, ack 7001.
> > The client sends 300 bytes with seq 1001. They are bytes 1001 to 1300.
> > The server acknowledges with ack 1301.
>
> Three messages are needed because each side must learn that the other has received its initial number. Random initial numbers make it hard for an outsider to forge segments and stop old segments from being mistaken for new ones.
>
> To close, each direction is shut down with its own FIN and ACK. The side that closes first waits in **TIME_WAIT** for twice the maximum segment lifetime. This lets it repeat the final ACK if that was lost, and lets old duplicates die out.


## 37.3 Reliable delivery and sliding windows

> [!sec]- Read 37.3
> Reliability comes from checksums, sequence numbers, acknowledgements and retransmission after a timeout. The simplest scheme is **stop-and-wait**: send one packet, wait for its ACK, send the next. On a long fast link it wastes nearly all the capacity. If a packet takes $L/R$ seconds to send, the **utilisation** of the link is
>
> $$U = \frac{L/R}{RTT + L/R}$$
>
> > [!example] Stop-and-wait on a fast link
> > $L = 12000$ bits, $R = 100$ Mbit/s, $RTT = 40$ ms, and ACK sending time is ignored.
> > $L/R = 12000/10^8$ s $= 0.12$ ms.
> > $U = 0.12/40.12 = 0.0030$, so the link is busy 0.3% of the time.
>
> A **sliding window** allows up to $N$ unacknowledged packets in flight, which multiplies the utilisation by $N$ until the link is full. Two classic versions differ in how they treat loss:
>
> - **Go-Back-N**: the receiver accepts packets only in order and sends cumulative ACKs. After a timeout the sender repeats the lost packet and everything after it. The receiver needs no buffer.
> - **Selective Repeat**: the receiver buffers packets that arrive out of order and acknowledges each one. Only lost packets are repeated.
>
> With $k$-bit sequence numbers, Go-Back-N allows a window of at most $2^k - 1$ and Selective Repeat at most $2^{k-1}$. Beyond that, a receiver cannot tell a new packet from a repeated old one. TCP is a mixture: its ACKs are cumulative, but receivers usually buffer out-of-order data and can report it with selective acknowledgements.


## 37.4 Throughput and flow control

> [!sec]- Read 37.4
> A sender with window $W$ bytes can send at most $W$ bytes in each round trip, so its throughput is at most $W/RTT$. The number of bytes needed to keep a path full is the **bandwidth-delay product**, $R \times RTT$. A window smaller than this leaves the link idle for part of each round trip.
>
> ```python
> def throughput(window_bytes, rtt, rate):
>     return min(rate, window_bytes * 8 / rtt)
>
> rate, rtt = 100e6, 0.08
> print(rate * rtt / 8)                                # 1000000.0
> print(round(throughput(65535, rtt, rate) / 1e6, 2))  # 6.55
> ```
>
> Here a 100 Mbit/s path with an 80 ms round trip holds a million bytes in flight. The TCP window field has only 16 bits, so without help the limit would be 65535 bytes and 6.55 Mbit/s. The **window scale** option, agreed in the handshake, multiplies the field by a power of two and allows windows of about 1 GiB.
>
> **Flow control** protects the receiver. Each ACK advertises the **receive window**, the free space in the receiver's buffer, and the sender keeps its unacknowledged data within it. If the window falls to zero, the sender sends small probes until space appears. Flow control is about a slow receiver, while congestion control, which comes next, is about a busy network. The sender obeys both by using $\min(cwnd, rwnd)$.


## 37.5 Congestion control

> [!sec]- Read 37.5
> If every sender ignored congestion, router queues would overflow, lost packets would be repeated, and useful throughput could collapse. TCP senders therefore keep a **congestion window** (`cwnd`) and treat loss as a sign that the network is full.
>
> - **Slow start**: begin with a small `cwnd` and double it every round trip. This continues until `cwnd` reaches the threshold `ssthresh` or a loss occurs. Despite its name it is exponential.
> - **Congestion avoidance**: above `ssthresh`, add one segment (MSS) per round trip.
> - **Three duplicate ACKs**: a segment was probably lost but later ones are arriving. Retransmit it at once (fast retransmit), set `ssthresh` to half of `cwnd`, and in TCP Reno continue from that halved window.
> - **Timeout**: a worse sign. Set `ssthresh` to half of `cwnd` and restart from `cwnd = 1`.
>
> The steady pattern of adding one and halving is **AIMD**, additive increase and multiplicative decrease. It is used because it moves competing flows towards equal shares: additive increase keeps the gap between two flows the same, and each halving cuts the gap in half.
>
> ```python
> cwnd, ssthresh, trace = 1, 8, []
> for rtt in range(1, 11):
>     trace.append(cwnd)
>     if rtt == 7:                         # three duplicate ACKs
>         ssthresh = cwnd = cwnd // 2
>     elif cwnd < ssthresh:
>         cwnd = min(2 * cwnd, ssthresh)   # slow start
>     else:
>         cwnd += 1                        # congestion avoidance
> print(trace)   # [1, 2, 4, 8, 9, 10, 11, 5, 6, 7]
> ```
>
> Real systems differ in detail. Modern stacks start with about ten segments. CUBIC, the usual default on Linux, grows the window as a cubic function of the time since the last loss, which suits paths with a large bandwidth-delay product.


## 37.6 Timeouts and round-trip estimation

> [!sec]- Read 37.6
> If the retransmission timeout (**RTO**) is too short, packets are repeated for no reason. If it is too long, recovery is slow. Round-trip times vary, so TCP keeps a running average and a running measure of variation. For each sample $S$:
>
> $$RTTVAR \leftarrow (1-\beta)\,RTTVAR + \beta \lvert SRTT - S \rvert$$
> $$SRTT \leftarrow (1-\alpha)\,SRTT + \alpha S$$
> $$RTO = SRTT + 4\,RTTVAR$$
>
> The usual constants are $\alpha = 1/8$ and $\beta = 1/4$. The variation is updated first, using the old average. These are **exponentially weighted** averages: a sample's influence shrinks by a factor $1-\alpha$ with every later sample.
>
> > [!example] One update
> > Before: $SRTT = 100$ ms, $RTTVAR = 10$ ms. The new sample is $S = 140$ ms.
> > $RTTVAR = 0.75 \times 10 + 0.25 \times 40 = 17.5$ ms.
> > $SRTT = 0.875 \times 100 + 0.125 \times 140 = 105$ ms.
> > $RTO = 105 + 4 \times 17.5 = 175$ ms.
>
> Implementations also impose a minimum, which the standard recommends to be one second and which many systems set lower. After a timeout the RTO is doubled, called **exponential backoff**. By **Karn's rule**, a segment that was retransmitted gives no sample, because the sender cannot tell which copy was acknowledged. Timestamps carried in the segments remove that doubt.

## Key Terms

[[37 Definitions#Port number|port number]], [[37 Definitions#UDP|UDP]], [[37 Definitions#Sequence number|sequence number]], [[37 Definitions#Acknowledgement number|acknowledgement number]], [[37 Definitions#Three-way handshake|three-way handshake]], [[37 Definitions#Sliding window|sliding window]], [[37 Definitions#Bandwidth-delay product|bandwidth-delay product]], [[37 Definitions#Flow control|flow control]], [[37 Definitions#Congestion control|congestion control]], [[37 Definitions#Slow start|slow start]], [[37 Definitions#AIMD|AIMD]], [[37 Definitions#Retransmission timeout|retransmission timeout]], [[37 Definitions#Go-Back-N|go-back-n]], [[37 Definitions#Selective Repeat|selective repeat]]

## Summary

TCP builds a reliable, ordered byte stream out of an unreliable network and adjusts its speed to what the network can carry.

---
Worked problems are in [[37 Practice Questions]] and the chapter paper is [[37 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 37})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 37, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
