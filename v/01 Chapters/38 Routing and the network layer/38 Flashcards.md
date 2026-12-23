---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 38
page: "flashcards"
tags: ["oc/ch38", "oc/flashcards"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 38"]]})
```

> [!tabs]
> [[38 Source Notes|Source]] [[38 Simple Notes|Simple]] [[38 Derivations|Proofs]] **Flashcards** [[38 Practice Questions|Questions]] [[38 Exam Paper|Paper]] [[38 Definitions|Defs]] [[38 Equations|Eqns]] [[37 Flashcards|◀ 37]] [[39 Flashcards|39 ▶]]

# 38 · Flashcards

> [!lede]
> 81 flashcards for chapter 38. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch38/definitions
Define: Forwarding::Moving one packet from a router's input to the correct output using its table.
Define: Routing::The network-wide process of working out the paths and filling in the forwarding tables.
Define: CIDR::Writing address blocks as an address and a prefix length, such as 10.1.0.0/16.
Define: Longest prefix match::The rule that a packet follows the matching table row with the most prefix bits.
Define: Default route::The prefix 0.0.0.0/0, which is used only when nothing more specific matches.
Define: Time to live::A header field lowered by one at each router, with the packet dropped at zero.
Define: Fragmentation::Splitting an IP packet into smaller ones to fit a link's maximum transmission unit.
Define: NAT::Rewriting private addresses and ports so that many hosts can share a public address.
Define: Distance vector::A routing method in which routers tell their neighbours their distances to all destinations.
Define: Link state::A routing method in which every router learns the whole topology and runs Dijkstra's algorithm.
Define: Count to infinity::The slow rise of distance estimates round a loop after a link fails.
Define: Autonomous system::A network, or group of networks, under one organisation's control with its own routing policy.
Define: BGP::The path vector protocol used to exchange routes between autonomous systems.

## Name the term
#flashcards/oc/ch38/terms
Which term means: Moving one packet from a router's input to the correct output using its table.::Forwarding
Which term means: The network-wide process of working out the paths and filling in the forwarding tables.::Routing
Which term means: Writing address blocks as an address and a prefix length, such as 10.1.0.0/16.::CIDR
Which term means: The rule that a packet follows the matching table row with the most prefix bits.::Longest prefix match
Which term means: The prefix 0.0.0.0/0, which is used only when nothing more specific matches.::Default route
Which term means: A header field lowered by one at each router, with the packet dropped at zero.::Time to live
Which term means: Splitting an IP packet into smaller ones to fit a link's maximum transmission unit.::Fragmentation
Which term means: Rewriting private addresses and ports so that many hosts can share a public address.::NAT
Which term means: A routing method in which routers tell their neighbours their distances to all destinations.::Distance vector
Which term means: A routing method in which every router learns the whole topology and runs Dijkstra's algorithm.::Link state
Which term means: The slow rise of distance estimates round a loop after a link fails.::Count to infinity
Which term means: A network, or group of networks, under one organisation's control with its own routing policy.::Autonomous system
Which term means: The path vector protocol used to exchange routes between autonomous systems.::BGP

## Equations
#flashcards/oc/ch38/equations
State the formula for: Hosts in a subnet::$H = 2^{32-n} - 2$
In $H = 2^{32-n} - 2$, what does each symbol mean?::$H$ = usable host addresses, $n$ = prefix length
When do you use: Hosts in a subnet?::Use for an ordinary IPv4 subnet. Leave out the minus 2 when counting all addresses in the block.
State the formula for: Bellman-Ford equation::$D_x(y) = \min_{v} \left\{ c(x,v) + D_v(y) \right\}$
In $D_x(y) = \min_{v} \left\{ c(x,v) + D_v(y) \right\}$, what does each symbol mean?::$D_x(y)$ = least cost from $x$ to $y$, $c(x,v)$ = cost of the link to neighbour $v$
When do you use: Bellman-Ford equation?::Use for one distance vector update. The $v$ that gives the minimum is the next hop.
State the formula for: Number of IPv4 fragments::$F = \left\lceil \frac{L - 20}{8 \lfloor (M - 20)/8 \rfloor} \right\rceil$
In $F = \left\lceil \frac{L - 20}{8 \lfloor (M - 20)/8 \rfloor} \right\rceil$, what does each symbol mean?::$L$ = total packet length in bytes, $M$ = MTU of the link in bytes
When do you use: Number of IPv4 fragments?::Use for a packet with a 20-byte header that is larger than the MTU.
State the formula for: Subnets in a block::$S = 2^{m-n}$
In $S = 2^{m-n}$, what does each symbol mean?::$S$ = number of subnets, $n$ = original prefix length, $m$ = new longer prefix length
When do you use: Subnets in a block?::Use for splitting a block into equal parts.

## Key facts
#flashcards/oc/ch38/facts
What is the difference between forwarding and routing?::Forwarding moves one packet using the table. Routing works out what the table should say.
How many usable hosts are in a /26?::62, from $2^6 - 2$.
What happens when the TTL reaches zero?::The router drops the packet and normally sends an ICMP time exceeded message.
In what units are IPv4 fragment offsets stored?::Units of 8 bytes.
Who reassembles IPv4 fragments?::The destination host.
How long are IPv6 addresses?::128 bits.
Which algorithm does a link state router run?::Dijkstra's algorithm, with itself as the source.
What does RIP use as infinity?::16 hops.
How does BGP avoid loops?::Each route lists the ASes on its path, and a router rejects a route that contains its own AS.
What does split horizon with poison reverse do?::It advertises an infinite cost to the neighbour that is the next hop for that route.

## Explain why
#flashcards/oc/ch38/why
Why is the longest matching prefix chosen?::It is the most specific information about the destination, so exceptions can be carved out of a large aggregated block.
Why must an IPv4 router recalculate the header checksum?::The TTL changes at every hop, and the checksum covers the header, so the old value would be wrong.
Why can the double colon appear only once in an IPv6 address?::It stands for an unknown number of zero groups. With two of them, the reader could not tell how many groups belong to each.
Why does count to infinity happen?::A router accepts a neighbour's distance without knowing that the neighbour's route goes back through itself, so the two raise their estimates in turn.
Why does BGP not simply choose the shortest path?::Autonomous systems are separate organisations, and their choices depend on contracts, cost and trust, so policy comes before length.

## True or false
#flashcards/oc/ch38/truefalse
True or false: A /20 block contains more addresses than a /24 block.::True. It holds $2^{12} = 4096$ addresses, compared with 256.
True or false: Fragments are put back together by the next router.::False. Only the destination host reassembles them.
True or false: In a distance vector protocol every router knows the whole topology.::False. It knows only the distances its neighbours report.
True or false: The default route matches every destination.::True. It has a prefix of length zero, so it loses to any other match.
True or false: Split horizon removes every possible count to infinity.::False. It fixes loops between two routers, but not all loops of three or more.
True or false: IPv6 headers have no checksum.::True. Link and transport layers already check for errors, so routers save the work.
True or false: Private addresses such as 10.0.0.5 can be used by many separate networks at once.::True. They are never routed on the public internet, so reuse causes no clash.

## Quick questions
#flashcards/oc/ch38/mcq
How many usable host addresses are there in 192.168.4.0/27?::30 ($2^5 = 32$ addresses, less the network and broadcast addresses.)
A table has 10.0.0.0/8, 10.1.0.0/16 and 10.1.2.0/24. Which row is used for 10.1.3.7?::10.1.0.0/16 (The /24 does not match because the third byte is 3. The /16 is the longest that does.)
Which field prevents packets from circling for ever?::TTL (Each router lowers it by one.)
A 3000-byte packet with a 20-byte header crosses a link with an MTU of 1500. How many fragments are made?::3 (There are 2980 bytes of data and at most 1480 per fragment, so 1480, 1480 and 20.)
Which statement about IPv6 is true?::Routers do not fragment packets (Only the sender may fragment, using path MTU discovery to pick a size.)
What does a link state router send, and to whom?::The state of its own links, to every router (It floods information about its own links. Distance vector routers send tables to neighbours.)
A BGP router receives a route whose AS path contains its own AS number. What does it do?::Rejects the route (Accepting it would create a loop.)
What does a home NAT router change in an outgoing packet?::The source address and source port (Replies are matched by the public port and rewritten back.)

## Cause and effect
#flashcards/oc/ch38/cause
What does this lead to: A packet is too big for the next IPv4 link and may be fragmented?::The router splits it into fragments, which the destination reassembles.
What does this lead to: A packet is too big for the next IPv6 link?::The router drops it and returns an error that gives the link's MTU.
What does this lead to: A routing loop exists for a short time?::Packets circle until their TTL runs out.
What does this lead to: One fragment is lost?::The whole original packet is lost, because it cannot be reassembled.
What does this lead to: An AS announces a longer prefix that belongs to someone else?::Traffic for those addresses is drawn to the wrong network.
What does this lead to: A link fails in a distance vector network without split horizon?::Neighbours may count up towards infinity.

## Common mistakes
#flashcards/oc/ch38/mistakes
What is wrong with: "A router uses the first matching row in its table."::It uses the longest matching prefix, whatever the order of the rows.
What is wrong with: "A /24 subnet has 256 usable host addresses."::It has 254, since the network and broadcast addresses are reserved.
What is wrong with: "NAT is the same as a firewall."::NAT translates addresses. It blocks unexpected incoming connections as a side effect, not as a designed policy.
What is wrong with: "IPv6 is just IPv4 with longer addresses."::The header is also fixed in length, has no checksum, and routers never fragment.
What is wrong with: "BGP finds the lowest-delay path across the internet."::It follows each network's policy first and does not measure delay.

## Sequences
#flashcards/oc/ch38/order
Put in order: Handling one IPv4 packet in a router::Receive the packet and check the header checksum → Lower the TTL and drop the packet if it reaches zero → Find the longest matching prefix for the destination → Fragment the packet if it is too large for the outgoing link → Update the header checksum → Send the packet to the next hop
Put in order: Link state routing after a link fails::A router detects that its link has failed → It creates a new link state packet with a higher sequence number → It floods the packet to all routers → Each router updates its copy of the map → Each router runs Dijkstra's algorithm again → Each router installs its new forwarding table

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
