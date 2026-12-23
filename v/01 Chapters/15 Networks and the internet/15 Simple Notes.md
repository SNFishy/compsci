---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 15
page: "simple"
tags: ["oc/ch15", "oc/simple"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 15"]]})
```

> [!tabs]
> [[15 Source Notes|Source]] **Simple** [[15 Derivations|Proofs]] [[15 Flashcards|Flashcards]] [[15 Practice Questions|Questions]] [[15 Exam Paper|Paper]] [[15 Definitions|Defs]] [[15 Equations|Eqns]] [[14 Simple Notes|◀ 14]] [[16 Simple Notes|16 ▶]]

# 15 · Networks and the internet (simple)

> [!lede]
> Chapter 15 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 15, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 15})
```

> [!oneline] In one sentence
> The internet breaks messages into small addressed packets, passes them from router to router, and puts them back together at the other end.

Imagine posting a long book one page at a time, each page in its own envelope. Every envelope has the address of the receiver, the address of the sender and a page number. The envelopes may travel by different routes and arrive in the wrong order, but the page numbers let the reader rebuild the book. If page 12 is missing, the reader can ask for it again.

Computers do the same with packets. Different jobs are done by different layers: one writes the message, one numbers the pages, one addresses the envelopes, and one carries them along each road.

## Moving data (15.1, 15.2)
- A [[15 Definitions#Protocol|protocol]] is a set of agreed rules.
- [[15 Definitions#Packet switching|Packet switching]] shares links between many users and can avoid broken ones.
- A [[15 Definitions#Router|router]] picks the next step for each packet.

## Layers and addresses (15.3, 15.4)
- The four layers are application, transport, network and link.
- The IP address says which device on the internet. The [[15 Definitions#MAC address|MAC address]] is used on one local link. The [[15 Definitions#Port number|port]] says which program.
- The [[15 Definitions#Subnet mask|subnet mask]] shows which part of an IP address is the network.

## Names and helpers (15.5)
- [[15 Definitions#Domain Name System|DNS]] is like a phone book: it turns a name into an IP address.
- [[15 Definitions#DHCP|DHCP]] hands out IP addresses automatically.
- [[15 Definitions#Network address translation|NAT]] lets a whole house share one public address.

## Kinds of network and safety (15.6, 15.7)
- Client-server has one central provider. Peer-to-peer has equals that share directly.
- Wi-Fi devices listen before they send, to avoid talking at the same time.
- A [[15 Definitions#Firewall|firewall]] checks traffic and blocks what the rules do not allow.

## Common mistakes
- Mixing up bits and bytes. Speeds are in bits per second, file sizes are usually in bytes.
- Saying the internet and the World Wide Web are the same thing. The web is one service that runs on the internet.
- Thinking a MAC address is used to route packets across the internet.

## Links to related chapters
- [[07 Simple Notes|7 · Compression, encryption and hashing]]: encryption keeps the packets private.
- [[37 Simple Notes|37 · TCP and UDP]]: how the transport layer makes delivery reliable.
- [[38 Simple Notes|38 · Routing and the network layer]]: how routers find good paths.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 15})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 15, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
