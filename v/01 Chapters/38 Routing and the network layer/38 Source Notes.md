---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 38
page: "source"
tags: ["oc/ch38", "oc/source"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 38"]]})
```

> [!tabs]
> **Source** [[38 Simple Notes|Simple]] [[38 Derivations|Proofs]] [[38 Flashcards|Flashcards]] [[38 Practice Questions|Questions]] [[38 Exam Paper|Paper]] [[38 Definitions|Defs]] [[38 Equations|Eqns]] [[37 Source Notes|◀ 37]] [[39 Source Notes|39 ▶]]

# 38 · Routing and the network layer

> [!lede]
> The full notes for chapter 38, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 38 · Source Notes
> Written for this site from read alongside *An Introduction to Computer Networks* (Dordal), with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 38, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 38})
```

## Contents
[[#38.1 The network layer and IPv4 addresses|38.1]] · [[#38.2 Forwarding by longest prefix match|38.2]] · [[#38.3 The IP header, fragmentation and NAT|38.3]] · [[#38.4 IPv6|38.4]] · [[#38.5 Distance vector routing|38.5]] · [[#38.6 Link state routing|38.6]] · [[#38.7 BGP and routing between networks|38.7]]

## 38.1 The network layer and IPv4 addresses

> [!sec]- Read 38.1
> The network layer carries packets from host to host across many links. Its service is **best effort**: packets may be lost, delayed, repeated or reordered. Two jobs are easy to confuse. **Forwarding** is what one router does to one packet, in nanoseconds: look up the destination and choose an output link. **Routing** is the slower, network-wide job of working out what the tables should say.
>
> An IPv4 address has 32 bits, written as four decimal bytes. Under **CIDR** (classless inter-domain routing) an address block is written `a.b.c.d/n`, where the first $n$ bits are the network prefix and the other $32-n$ identify the host. A block holds $2^{32-n}$ addresses. In an ordinary subnet the all-zeros host part names the network and the all-ones host part is the broadcast address, leaving $2^{32-n}-2$ for hosts. (A /31 on a point-to-point link is an agreed exception.)
>
> > [!example] Finding the network of 172.16.77.130/21
> > 21 bits cover two whole bytes and 5 bits of the third.
> > The mask's third byte is 11111000 = 248, so blocks step by $256 - 248 = 8$.
> > The multiple of 8 at or below 77 is 72, so the network is 172.16.72.0/21.
> > The broadcast address is 172.16.79.255.
> > Usable hosts: $2^{11} - 2 = 2046$.
>
> ```python
> import ipaddress
> net = ipaddress.ip_interface("172.16.77.130/21").network
> print(net)                    # 172.16.72.0/21
> print(net.broadcast_address)  # 172.16.79.255
> print(net.num_addresses - 2)  # 2046
> ```
>
> Some ranges are private and never routed on the public internet: 10.0.0.0/8, 172.16.0.0/12 and 192.168.0.0/16.


## 38.2 Forwarding by longest prefix match

> [!sec]- Read 38.2
> A forwarding table maps prefixes to next hops. Prefixes may overlap, so a destination can match several rows. The rule is **longest prefix match**: use the matching row with the most prefix bits, because it is the most specific. The **default route** 0.0.0.0/0 matches everything, but only wins if nothing else matches.
>
> > [!example] Which row wins?
> > Table: 10.0.0.0/8 to A, 10.20.0.0/16 to B, 10.20.128.0/17 to C, 0.0.0.0/0 to D.
> > 10.20.200.5: matches /8, /16 and /17 (since 200 ≥ 128), so C.
> > 10.20.30.5: matches /8 and /16 only, so B.
> > 11.1.1.1: matches only the default, so D.
>
> ```python
> import ipaddress as ip
> table = {"10.0.0.0/8": "A", "10.20.0.0/16": "B",
>          "10.20.128.0/17": "C", "0.0.0.0/0": "D"}
>
> def lookup(addr):
>     a = ip.ip_address(addr)
>     hits = [n for n in map(ip.ip_network, table) if a in n]
>     return table[str(max(hits, key=lambda n: n.prefixlen))]
>
> print([lookup(a) for a in ("10.20.200.5", "10.20.30.5", "11.1.1.1")])   # ['C', 'B', 'D']
> ```
>
> This rule makes **route aggregation** possible. A provider that owns 200.23.16.0/20 can advertise that one prefix for the sixteen /24 networks inside it. If one customer moves to another provider, the new provider advertises the customer's /24, and the longer prefix wins everywhere. Real routers search in hardware, or with a **trie** that branches on address bits, so a lookup takes at most 32 steps whatever the size of the table.


## 38.3 The IP header, fragmentation and NAT

> [!sec]- Read 38.3
> An IPv4 header is at least 20 bytes. Its fields include the total length, a **time to live** (TTL), the protocol above (6 for TCP, 17 for UDP), a header checksum and the two addresses. Each router lowers the TTL by one and drops the packet when it reaches zero, so a routing loop cannot trap packets for ever. The checksum must be updated at each hop because the TTL has changed.
>
> Each link has a **maximum transmission unit** (MTU). An IPv4 router may split a packet that is too big for the next link. This is **fragmentation**. Offsets are stored in units of 8 bytes, so every fragment's data except the last must be a multiple of 8 bytes. The destination reassembles, and losing one fragment loses the whole packet.
>
> > [!example] A 4000-byte packet and an MTU of 1500
> > Data: $4000 - 20 = 3980$ bytes. Each fragment has its own 20-byte header.
> > Largest data per fragment: 1480 bytes, which is a multiple of 8.
> > Fragments carry 1480, 1480 and 1020 bytes, at offsets 0, 185 and 370.
>
> **Network address translation** (NAT) lets many private hosts share one public address. The router rewrites the source address and port of outgoing packets, and remembers the mapping in a table so that it can reverse it for replies. NAT has stretched the supply of IPv4 addresses, but an outside host cannot start a connection inwards unless a mapping already exists. It also breaks the idea that addresses identify end hosts.


## 38.4 IPv6

> [!sec]- Read 38.4
> IPv4 offers about 4.3 billion addresses, which is fewer than there are devices. **IPv6** uses 128-bit addresses, written as eight groups of four hex digits separated by colons. Leading zeros in a group may be dropped, and one run of all-zero groups may be replaced by a double colon.
>
> ```text
> 2001:0db8:0000:0000:0000:ff00:0042:8329
> 2001:db8::ff00:42:8329        (the same address, shortened)
> ```
>
> The double colon can be used only once, or the reader could not tell how many groups each one stood for. A typical subnet is a /64, leaving 64 bits for the interface part.
>
> The header was simplified as well:
>
> | Feature | IPv4 | IPv6 |
> |---|---|---|
> | Address size | 32 bits | 128 bits |
> | Header length | 20 to 60 bytes | 40 bytes fixed, plus extension headers |
> | Header checksum | Yes | No |
> | Fragmentation | Routers or sender | Sender only |
> | Hop counter | TTL | Hop limit |
> | Finding a neighbour's link address | ARP broadcast | Neighbour discovery by multicast |
>
> With no checksum to update and no fragmentation, routers do less work per packet. A sender uses **path MTU discovery** to learn the largest size that will fit: a router that cannot forward a packet drops it and returns an error message giving its MTU.
>
> The two versions are not compatible on the wire. Networks move across using **dual stack** hosts that run both, tunnels that carry IPv6 inside IPv4 packets, and translators at the boundary.


## 38.5 Distance vector routing

> [!sec]- Read 38.5
> In a **distance vector** protocol each router knows only its neighbours and what they tell it. Let $D_x(y)$ be the cost from $x$ to $y$ and $c(x,v)$ the link cost to neighbour $v$. The Bellman-Ford equation says
>
> $$D_x(y) = \min_v \{ c(x,v) + D_v(y) \}$$
>
> Each router sends its list of distances to its neighbours, recalculates when it hears from them, and sends an update if anything changed. If link costs stay fixed, the values settle on the true shortest distances.
>
> > [!example] One update
> > Router X has neighbours A (cost 2) and B (cost 5).
> > A reports a distance of 9 to Z, and B reports 4.
> > Through A: $2 + 9 = 11$. Through B: $5 + 4 = 9$.
> > So $D_X(Z) = 9$, next hop B.
>
> Good news spreads quickly and bad news slowly. Suppose A, B and C are in a line with links of cost 1 and the link from A to B fails. B hears that C can reach A at cost 2, not knowing that C's route goes through B itself, so B sets its cost to 3. C then sets 4, B sets 5, and so on. This is **count to infinity**.
>
> Two patches help. RIP treats 16 as infinity, which bounds the counting. **Split horizon** with poison reverse means telling a neighbour "infinity" for any route that goes through that neighbour. It cures loops of two routers, but not longer ones.


## 38.6 Link state routing

> [!sec]- Read 38.6
> In a **link state** protocol each router learns the whole map. It measures the cost to each neighbour, puts this in a link state packet with a sequence number, and sends it to every router by **reliable flooding**: pass each new packet on to every link except the one it came from, and drop copies already seen. Every router then holds the same graph and runs **Dijkstra's algorithm** from itself. OSPF works this way.
>
> | | Distance vector | Link state |
> |---|---|---|
> | Each router knows | Distances its neighbours report | The full topology |
> | Sends | Whole vector, to neighbours only | Its own links, to everyone |
> | Computation | Bellman-Ford step | Dijkstra, $O(E \log V)$ with a heap |
> | Convergence | Can be slow, count to infinity | Fast, brief loops possible |
> | A faulty router | Wrong distances spread through others | Can lie only about its own links |
>
> Forwarding with Dijkstra is consistent because of a simple property: if the shortest path from $x$ to $y$ goes through $v$, the rest of the path is a shortest path from $v$ to $y$. So as long as all maps agree, each hop moves the packet strictly closer to its destination and no loop can form. While maps differ, just after a change, short-lived loops are possible, and the TTL limits the damage.
>
> Large networks are split into **areas**, so that flooding and the graph stay small.


## 38.7 BGP and routing between networks

> [!sec]- Read 38.7
> The internet is a collection of **autonomous systems** (ASes), each run by one organisation. Inside an AS, an interior protocol such as OSPF looks for low-cost paths. Between ASes, the **Border Gateway Protocol** (BGP) is used, and its main concern is policy: who is paid, who is trusted, whose traffic may cross.
>
> BGP is a **path vector** protocol. A route advertisement carries a prefix and the full list of ASes on the way to it. A router that sees its own AS number in the list rejects the route, so loops are avoided without counting to infinity. BGP speakers exchange routes over TCP connections.
>
> When several routes to the same prefix exist, a router compares them in order. The main steps are:
>
> 1. Highest **local preference**, set by the operator's policy.
> 2. Shortest AS path.
> 3. Nearest exit from this AS, called **hot potato** routing.
> 4. Tie-breaks such as the lowest router identifier.
>
> Business relationships decide what is advertised. An AS tells its customers about every route, since they pay for access. It tells its peers and providers only about its own and its customers' prefixes, because otherwise it would carry other people's traffic for nothing.
>
> BGP trusts what it hears. An AS that wrongly announces someone else's prefix, or a longer prefix inside it, can pull traffic towards itself. This is **prefix hijacking**. Signed records of which AS may originate a prefix (RPKI) let routers reject many such announcements.

## Key Terms

[[38 Definitions#Forwarding|forwarding]], [[38 Definitions#Routing|routing]], [[38 Definitions#CIDR|CIDR]], [[38 Definitions#Longest prefix match|longest prefix match]], [[38 Definitions#Default route|default route]], [[38 Definitions#Time to live|time to live]], [[38 Definitions#Fragmentation|fragmentation]], [[38 Definitions#NAT|NAT]], [[38 Definitions#Distance vector|distance vector]], [[38 Definitions#Link state|link state]], [[38 Definitions#Count to infinity|count to infinity]], [[38 Definitions#Autonomous system|autonomous system]], [[38 Definitions#BGP|BGP]]

## Summary

Routers forward each packet using the longest matching prefix in a table, and routing protocols fill that table in.

---
Worked problems are in [[38 Practice Questions]] and the chapter paper is [[38 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 38})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 38, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
