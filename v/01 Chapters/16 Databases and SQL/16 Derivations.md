---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 16
page: "derivations"
tags: ["oc/ch16", "oc/derivations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 16"]]})
```

> [!tabs]
> [[16 Source Notes|Source]] [[16 Simple Notes|Simple]] **Proofs** [[16 Flashcards|Flashcards]] [[16 Practice Questions|Questions]] [[16 Exam Paper|Paper]] [[16 Definitions|Defs]] [[16 Equations|Eqns]] [[15 Derivations|◀ 15]] [[17 Derivations|17 ▶]]

# 16 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 16, step by step. Practise putting the steps in order in [[Build the Proof]].

## Normalising a booking table to 3NF

> [!given] Start
> Booking(RoomNo, Date, GuestID, GuestName, RoomType, RoomPrice), with key RoomNo and Date, where RoomPrice depends on RoomType

1. All values are atomic, there are no repeating groups and there is a key, so it is in 1NF.
2. RoomType and RoomPrice depend only on RoomNo, part of the key. Move them to Room(RoomNo, RoomType, RoomPrice).
3. Booking(RoomNo, Date, GuestID, GuestName) and Room are now both in 2NF.
4. In Booking, GuestName depends on GuestID, a non-key attribute. Move it to Guest(GuestID, GuestName).
5. In Room, RoomPrice depends on RoomType, a non-key attribute. Move it to RoomType(RoomType, RoomPrice).

> [!result] Result
> Booking(RoomNo, Date, GuestID), Guest(GuestID, GuestName), Room(RoomNo, RoomType) and RoomType(RoomType, RoomPrice), all in 3NF

## How a two-table query is worked out

> [!given] Start
> Customer has 3 rows, Orders has 3 rows, and the query joins them on CustomerID and keeps Total > 20

1. Pair every customer with every order: $3 \times 3 = 9$ pairs.
2. Keep the pairs where the two CustomerID values match: 3 pairs, one for each order.
3. Keep the pairs where Total is more than 20: 2 pairs.
4. Sort them by the ORDER BY column.
5. Output only the columns named after SELECT.

> [!result] Result
> two rows that hold a name and a total (a real database avoids building all 9 pairs)

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
