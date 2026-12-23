---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 15
page: "derivations"
tags: ["oc/ch15", "oc/derivations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 15"]]})
```

> [!tabs]
> [[15 Source Notes|Source]] [[15 Simple Notes|Simple]] **Proofs** [[15 Flashcards|Flashcards]] [[15 Practice Questions|Questions]] [[15 Exam Paper|Paper]] [[15 Definitions|Defs]] [[15 Equations|Eqns]] [[14 Derivations|◀ 14]] [[16 Derivations|16 ▶]]

# 15 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 15, step by step. Practise putting the steps in order in [[Build the Proof]].

## Finding a subnet and its host range

> [!given] Start
> a device has address 172.20.9.77 and mask 255.255.255.224

1. The mask has 27 ones, because 224 is 11100000. So there are $32 - 27 = 5$ host bits.
2. The last byte of the address is 77 = 01001101.
3. AND with 11100000 gives 01000000 = 64, so the network identifier is 172.20.9.64.
4. The broadcast address has all host bits set to 1: 01011111 = 95.
5. Usable addresses are those between: 172.20.9.65 to 172.20.9.94.

> [!result] Result
> $2^5 - 2 = 30$ usable hosts on the subnet 172.20.9.64/27

## Following a web request down and up the stack

> [!given] Start
> a browser asks for a page from a server on another network

1. The application layer writes an HTTP request.
2. The transport layer adds a client port and server port 80 or 443, and a sequence number.
3. The network layer adds the IP address of the client and of the server.
4. The link layer adds the MAC address of the next device, the router, and sends the frame.
5. Each router removes the frame, reads the destination IP address, and builds a new frame for the next hop.
6. At the server each layer removes its own header and passes the rest up.

> [!result] Result
> the web server program receives the original HTTP request

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
