---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 15
page: "flashcards"
tags: ["oc/ch15", "oc/flashcards"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 15"]]})
```

> [!tabs]
> [[15 Source Notes|Source]] [[15 Simple Notes|Simple]] [[15 Derivations|Proofs]] **Flashcards** [[15 Practice Questions|Questions]] [[15 Exam Paper|Paper]] [[15 Definitions|Defs]] [[15 Equations|Eqns]] [[14 Flashcards|◀ 14]] [[16 Flashcards|16 ▶]]

# 15 · Flashcards

> [!lede]
> 87 flashcards for chapter 15. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch15/definitions
Define: Protocol::A set of rules that devices follow so that they can communicate.
Define: Packet switching::Splitting a message into packets that are sent separately and may take different routes.
Define: Circuit switching::Setting up one dedicated path between two devices for the whole of a communication.
Define: Router::A device that connects networks and forwards packets towards their destination using IP addresses.
Define: Gateway::A device that joins networks that use different protocols by changing the packet headers and trailers.
Define: MAC address::A 48-bit identifier of a network interface, used to deliver frames on a local link.
Define: Port number::A number that identifies which program on a device should receive the data.
Define: Subnet mask::A 32-bit pattern with 1s for the network part and 0s for the host part of an IPv4 address.
Define: Domain Name System::The distributed system that translates domain names into IP addresses.
Define: DHCP::A protocol that gives a device an IP address and other settings automatically when it joins a network.
Define: Network address translation::Replacing private addresses and ports with a public address and port as packets leave a network, and reversing it for replies.
Define: Firewall::Hardware or software that checks traffic between networks and blocks what its rules do not allow.
Define: Client-server model::A network design in which clients request services from a central server.
Define: CSMA/CA::A method used on wireless networks where a device listens first, waits a random time and expects an acknowledgement, to avoid collisions.

## Name the term
#flashcards/oc/ch15/terms
Which term means: A set of rules that devices follow so that they can communicate.::Protocol
Which term means: Splitting a message into packets that are sent separately and may take different routes.::Packet switching
Which term means: Setting up one dedicated path between two devices for the whole of a communication.::Circuit switching
Which term means: A device that connects networks and forwards packets towards their destination using IP addresses.::Router
Which term means: A device that joins networks that use different protocols by changing the packet headers and trailers.::Gateway
Which term means: A 48-bit identifier of a network interface, used to deliver frames on a local link.::MAC address
Which term means: A number that identifies which program on a device should receive the data.::Port number
Which term means: A 32-bit pattern with 1s for the network part and 0s for the host part of an IPv4 address.::Subnet mask
Which term means: The distributed system that translates domain names into IP addresses.::Domain Name System
Which term means: A protocol that gives a device an IP address and other settings automatically when it joins a network.::DHCP
Which term means: Replacing private addresses and ports with a public address and port as packets leave a network, and reversing it for replies.::Network address translation
Which term means: Hardware or software that checks traffic between networks and blocks what its rules do not allow.::Firewall
Which term means: A network design in which clients request services from a central server.::Client-server model
Which term means: A method used on wireless networks where a device listens first, waits a random time and expects an acknowledgement, to avoid collisions.::CSMA/CA

## Equations
#flashcards/oc/ch15/equations
State the formula for: Bit rate and baud rate::$\text{bit rate} = \text{baud rate} \times \log_2 L$
In $\text{bit rate} = \text{baud rate} \times \log_2 L$, what does each symbol mean?::$L$ = number of signal levels, $\log_2 L$ = bits carried by each signal change
When do you use: Bit rate and baud rate?::Use when a signal can take more than two levels.
State the formula for: Transmission time::$t = \frac{8S}{R} + \ell$
In $t = \frac{8S}{R} + \ell$, what does each symbol mean?::$t$ = total time in seconds, $S$ = file size in bytes, $R$ = bit rate in bits per second, $\ell$ = latency in seconds
When do you use: Transmission time?::Use for a file sent over one link. Leave out the latency if the question does not give it.
State the formula for: Usable hosts on a subnet::$N = 2^{32 - p} - 2$
In $N = 2^{32 - p} - 2$, what does each symbol mean?::$N$ = number of usable host addresses, $p$ = number of 1s in the subnet mask
When do you use: Usable hosts on a subnet?::Use for an IPv4 subnet, where the all-0s and all-1s host addresses are reserved.
State the formula for: PageRank::$PR(A) = (1 - d) + d \sum_{i=1}^{n} \frac{PR(T_i)}{C(T_i)}$
In $PR(A) = (1 - d) + d \sum_{i=1}^{n} \frac{PR(T_i)}{C(T_i)}$, what does each symbol mean?::$PR(A)$ = rank of page A, $d$ = damping factor, $T_i$ = a page that links to A, $C(T_i)$ = number of links going out of that page, $n$ = number of pages linking to A
When do you use: PageRank?::Use for one round of calculation, then repeat until the values settle (OCR).

## Key facts
#flashcards/oc/ch15/facts
Name the four layers of the TCP/IP stack from top to bottom.::Application, transport, network (internet), link.
Which layer adds the source and destination IP addresses?::The network layer.
What does a router use to decide where to send a packet next?::The destination IP address and its routing table.
What does the DNS do?::It translates a domain name into an IP address.
Which port does HTTPS normally use?::443
How many bits are in an IPv4 address and in an IPv6 address?::32 and 128.
How do you find the network identifier from an IP address?::Do a bitwise AND of the address with the subnet mask.
What does DHCP give a device?::An IP address, subnet mask, default gateway and DNS server address.
What does RTS/CTS stand for?::Request to Send and Clear to Send.
What does stateful inspection do that packet filtering does not?::It keeps track of current connections and checks that packets belong to one.
Why might live video use UDP?::Late packets are useless, so speed matters more than resending lost ones.
What does the time to live field prevent?::Packets travelling round the network for ever.

## Explain why
#flashcards/oc/ch15/why
Why are network protocols split into layers?::Each layer has one job and a fixed interface to its neighbours. A layer can be changed or replaced without rewriting the others.
Why do packets need sequence numbers?::Packets can take different routes and arrive out of order or be lost. The numbers let the receiver put them in order and notice a missing one.
Why does Wi-Fi use collision avoidance rather than collision detection?::A wireless device cannot reliably hear another signal while it is sending, because its own signal is much stronger. It also may not hear hidden nodes.
Why is NAT useful?::Many devices with private addresses can share one public IPv4 address. This helps because there are not enough IPv4 addresses for every device.
Why must form data be checked on the server even if JavaScript has already checked it?::Code in the browser can be switched off or changed by the user. Only the server check can be trusted to protect the database.

## True or false
#flashcards/oc/ch15/truefalse
True or false: A star network fails completely if one cable to a computer breaks.::False. Only that computer is cut off. A failure of the central switch would stop the network.
True or false: Packets from one message can arrive in a different order from the order they were sent.::True. They can take different routes.
True or false: A subnet mask of 255.255.255.192 leaves 6 bits for hosts.::True. 192 is 11000000, which has six 0s.
True or false: UDP guarantees that every packet arrives.::False. UDP does not acknowledge or resend. TCP does.
True or false: The World Wide Web is another name for the internet.::False. The web is a set of linked pages, one of the services that use the internet.
True or false: A baud rate can be lower than the bit rate.::True. This happens when each signal change carries more than one bit.
True or false: Private IP addresses are routed on the public internet.::False. They are only used inside local networks, so NAT is needed.
True or false: Circuit switching reserves its path even when no data is being sent.::True. The path is dedicated for the whole communication.

## Quick questions
#flashcards/oc/ch15/mcq
Which layer of the TCP/IP stack splits data into numbered segments and asks for lost ones to be sent again?::Transport (TCP works at the transport layer.)
A device has address 10.4.7.200 with subnet mask 255.255.255.0. What is its network identifier?::10.4.7.0 (ANDing with 255 keeps a byte, and ANDing with 0 clears it.)
What happens to the addresses in a packet as it crosses several routers (with no NAT)?::The MAC addresses change at each hop and the IP addresses stay the same (A MAC address is only used on one link.)
A signal has 8 levels and a baud rate of 2000. What is the bit rate?::6000 bits per second (Eight levels carry 3 bits per signal change.)
Which is an advantage of a peer-to-peer network over client-server?::It does not depend on a central server (Every peer has equal status, so no single machine is essential.)
Which service gives a new laptop its IP address when it joins a network?::DHCP (DHCP leases an address and supplies the other settings.)
Which method blocks a packet because it does not belong to any current connection?::Stateful inspection (Stateful inspection keeps a record of open connections.)
Which malware spreads across a network without needing to attach to a file?::Worm (A worm is self-contained and copies itself.)

## Cause and effect
#flashcards/oc/ch15/cause
What does this lead to: A packet's time to live reaches zero?::The router discards the packet
What does this lead to: Two devices have different network identifiers?::Packets between them go through a router
What does this lead to: A TCP segment is not acknowledged in time?::The sender sends it again
What does this lead to: Bits on parallel wires arrive at different times?::Parallel transmission is limited to short distances
What does this lead to: The central switch of a star network fails?::No device on it can communicate
What does this lead to: A signal change can take 4 levels?::The bit rate is double the baud rate
What does this lead to: A wireless device receives no acknowledgement?::It waits a random time and sends again

## Common mistakes
#flashcards/oc/ch15/mistakes
What is wrong with: "A 10 Mbit/s link sends a 10 MB file in 1 second."::A byte is 8 bits, so 10 MB is 80 Mbit and takes 8 seconds.
What is wrong with: "A router uses MAC addresses to find a path across the internet."::Routers use IP addresses. MAC addresses are only used on each local link.
What is wrong with: "A subnet with 8 host bits has 256 usable host addresses."::It has 254, because the network and broadcast addresses are reserved.
What is wrong with: "DNS gives your computer its IP address."::DHCP does that. DNS translates domain names into IP addresses.
What is wrong with: "Hiding the SSID makes a wireless network secure."::The name can still be discovered. Strong encryption such as WPA2 or WPA3 is needed.

## Sequences
#flashcards/oc/ch15/order
Put in order: A DNS lookup with nothing cached::The browser asks the DNS resolver for the address of the domain name → The resolver asks a root server → The root server replies with the server for the top-level domain → The top-level domain server replies with the authoritative server → The authoritative server replies with the IP address → The resolver caches the address and returns it to the browser
Put in order: Sending data down the TCP/IP stack::The application creates the data using a protocol such as HTTP → The transport layer splits it into segments and adds port numbers → The network layer adds source and destination IP addresses → The link layer adds MAC addresses → The bits are sent over the physical link

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
