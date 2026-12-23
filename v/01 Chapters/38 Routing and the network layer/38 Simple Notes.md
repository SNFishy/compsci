---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 38
page: "simple"
tags: ["oc/ch38", "oc/simple"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 38"]]})
```

> [!tabs]
> [[38 Source Notes|Source]] **Simple** [[38 Derivations|Proofs]] [[38 Flashcards|Flashcards]] [[38 Practice Questions|Questions]] [[38 Exam Paper|Paper]] [[38 Definitions|Defs]] [[38 Equations|Eqns]] [[37 Simple Notes|◀ 37]] [[39 Simple Notes|39 ▶]]

# 38 · Routing and the network layer (simple)

> [!lede]
> Chapter 38 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 38, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 38})
```

> [!oneline] In one sentence
> Routers are like sorting offices: each one reads the address, picks the best next office from a table and passes the parcel on.

A sorting office does not know the way to every house. It knows that parcels for Scotland go north, and that parcels for one particular street in Glasgow go on a special van. If both rules fit, the more exact one wins. That is longest prefix match.

The offices also have to agree on good routes. They can gossip ("I can reach Leeds in three hours") or each draw the full map and work out the best way. Gossip is distance vector, and maps are link state.

## Addresses and tables (38.1, 38.2)
- An address has a network part and a host part. The number after the slash says how long the network part is.
- A /24 block has 256 addresses, of which 254 can be given to hosts.
- Routers use the [[38 Definitions#Longest prefix match|longest prefix match]]: the most exact rule wins.

## Inside a packet (38.3, 38.4)
- The TTL drops by one at each router, so lost packets die.
- Packets that are too big are cut into [[38 Definitions#Fragmentation|fragments]].
- [[38 Definitions#NAT|NAT]] lets a whole home share one public address.
- IPv6 has far longer addresses and a simpler header.

## Finding routes inside a network (38.5, 38.6)
- [[38 Definitions#Distance vector|Distance vector]] routers tell their neighbours how far everything is.
- Bad news can travel slowly, which is the count to infinity problem.
- [[38 Definitions#Link state|Link state]] routers share the map and each run Dijkstra's algorithm.

## Routes between networks (38.7)
- The internet is made of many separately run networks.
- BGP passes on the list of networks along each route.
- Choices depend on business policy, not only on distance.

## Common mistakes
- Picking the first matching row in a table, not the longest match.
- Forgetting to subtract the network and broadcast addresses when counting hosts.
- Giving fragment offsets in bytes. They are in units of 8 bytes.

## Links to related chapters
- [[29 Simple Notes|29 · Graph algorithms]]: Dijkstra and Bellman-Ford are the engines of routing.
- [[37 Simple Notes|37 · TCP and UDP]]: the transport layer that rides on top of IP.
- [[14 Simple Notes|14 · Trees, graphs and pathfinding]]: a first look at shortest paths.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 38})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 38, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
