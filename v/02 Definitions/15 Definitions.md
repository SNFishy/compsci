---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 15
page: "defs"
tags: ["oc/ch15", "oc/definitions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 15"]]})
```

> [!tabs]
> [[15 Source Notes|Source]] [[15 Simple Notes|Simple]] [[15 Derivations|Proofs]] [[15 Flashcards|Flashcards]] [[15 Practice Questions|Questions]] [[15 Exam Paper|Paper]] **Defs** [[15 Equations|Eqns]] [[14 Definitions|◀ 14]] [[16 Definitions|16 ▶]]

# 15 · Definitions

> [!hero] Chapter 15: Networks and the internet

> [!lede]
> Chapter 15: Networks and the internet

> [!about]- How this page works
> All chapters together: [[All Definitions]].

## Definitions this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Definitions", chapter: true})
```

### Protocol
A set of rules that devices follow so that they can communicate.

### Packet switching
Splitting a message into packets that are sent separately and may take different routes.

### Circuit switching
Setting up one dedicated path between two devices for the whole of a communication.

### Router
A device that connects networks and forwards packets towards their destination using IP addresses.

### Gateway
A device that joins networks that use different protocols by changing the packet headers and trailers.

### MAC address
A 48-bit identifier of a network interface, used to deliver frames on a local link.

### Port number
A number that identifies which program on a device should receive the data.

### Subnet mask
A 32-bit pattern with 1s for the network part and 0s for the host part of an IPv4 address.

### Domain Name System
The distributed system that translates domain names into IP addresses.

### DHCP
A protocol that gives a device an IP address and other settings automatically when it joins a network.

### Network address translation
Replacing private addresses and ports with a public address and port as packets leave a network, and reversing it for replies.

### Firewall
Hardware or software that checks traffic between networks and blocks what its rules do not allow.

### Client-server model
A network design in which clients request services from a central server.

### CSMA/CA
A method used on wireless networks where a device listens first, waits a random time and expects an acknowledgement, to avoid collisions.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
