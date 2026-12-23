---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 37
page: "simple"
tags: ["oc/ch37", "oc/simple"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 37"]]})
```

> [!tabs]
> [[37 Source Notes|Source]] **Simple** [[37 Derivations|Proofs]] [[37 Flashcards|Flashcards]] [[37 Practice Questions|Questions]] [[37 Exam Paper|Paper]] [[37 Definitions|Defs]] [[37 Equations|Eqns]] [[36 Simple Notes|◀ 36]] [[38 Simple Notes|38 ▶]]

# 37 · TCP and UDP (simple)

> [!lede]
> Chapter 37 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 37, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 37})
```

> [!oneline] In one sentence
> UDP is like posting a card and hoping, while TCP is like a phone call where the other person keeps saying "got that, go on".

Imagine sending a book to a friend one page at a time by post. You number the pages. Your friend writes back "I have everything up to page 12". If you hear nothing for a while, you send the page again. That is TCP: numbering, confirming and repeating.

Waiting for a reply after every page would take for ever, so you keep several pages in the post at once. If pages start going missing, the post is overloaded, so you slow down. Then you slowly speed up again to find the limit.

## Two ways to send (37.1)
- [[37 Definitions#UDP|UDP]] sends separate messages with no promises. It is quick and simple.
- TCP gives a reliable, ordered stream of bytes, with some delay to set up.
- [[37 Definitions#Port number|Port numbers]] get data to the right program.

## Starting and numbering (37.2)
- The [[37 Definitions#Three-way handshake|three-way handshake]] is SYN, SYN with ACK, then ACK.
- Every byte has a number. An ACK gives the next byte wanted.
- SYN and FIN each use up one number.

## Going faster (37.3, 37.4)
- Sending one packet at a time wastes a long link.
- A [[37 Definitions#Sliding window|sliding window]] keeps many packets in flight.
- To fill a link, the window must be at least the speed times the round-trip time.

## Sharing the network (37.5, 37.6)
- Slow start doubles the window each round trip to find the limit quickly.
- Then the window grows by one and is halved when a packet is lost.
- The timeout adapts to the average delay and to how much the delay varies.

## Common mistakes
- Mixing up flow control (protects the receiver) and congestion control (protects the network).
- Forgetting to convert between bits and bytes.
- Thinking that slow start is slow. The window doubles every round trip.

## Links to related chapters
- [[15 Simple Notes|15 · Networks and the internet]]: where the transport layer fits in the stack.
- [[38 Simple Notes|38 · Routing and the network layer]]: how the packets underneath TCP find their way.
- [[45 Simple Notes|45 · Cryptography and network security]]: TLS runs on top of a TCP connection.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 37})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 37, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
