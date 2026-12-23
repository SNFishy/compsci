---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 6
page: "simple"
tags: ["oc/ch06", "oc/simple"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 6"]]})
```

> [!tabs]
> [[06 Source Notes|Source]] **Simple** [[06 Derivations|Proofs]] [[06 Flashcards|Flashcards]] [[06 Practice Questions|Questions]] [[06 Exam Paper|Paper]] [[06 Definitions|Defs]] [[06 Equations|Eqns]] [[05 Simple Notes|◀ 5]] [[07 Simple Notes|7 ▶]]

# 6 · Text, images and sound as data (simple)

> [!lede]
> Chapter 6 in plain words: what each idea means, a worked example, how exams test it, then a quick summary and the common mistakes.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 6, page: "Simple"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 6})
```

> [!oneline] In one sentence
> Everything is turned into numbers: letters by a code book, pictures by a grid of coloured dots, and sounds by measuring the wave thousands of times a second.

Imagine describing a picture to someone over the phone. One way is to read out the colour of every square on a sheet of graph paper. That works for any picture, but it takes a long time. The other way is to say "draw a red circle, 5 cm across, in the middle". That is quick and can be drawn at any size, but it would be hopeless for a photo of a crowd. These are bitmaps and vectors.

Sound is like recording the temperature through a day. If you check it once an hour, you get a fair picture. If you check twice a day you miss the hot afternoon. Checking more often (sample rate) and with a finer thermometer (sample resolution) gives a better record, but more numbers to write down.

## Text (6.2)
- [[06 Definitions#ASCII|ASCII]] has 128 characters; [[06 Definitions#Unicode|Unicode]] covers all languages.
- `A` is 65 and `a` is 97.
- The character `7` is not the number 7.

## Spotting errors (6.3)
- A [[06 Definitions#Parity bit|parity bit]] makes the number of 1s even or odd.
- [[06 Definitions#Majority voting|Majority voting]] can fix an error, but sends everything three times.
- A [[06 Definitions#Check digit|check digit]] catches typing mistakes in codes.

## Pictures (6.4 and 6.5)
- Bitmap size is width × height × [[06 Definitions#Colour depth|colour depth]].
- Vectors store shapes and never go blocky.
- Use bitmaps for photos and vectors for logos.

## Sound (6.6 and 6.7)
- Size is [[06 Definitions#Sample rate|sample rate]] × bits × seconds × channels.
- Sample at twice the highest frequency or more.
- [[06 Definitions#MIDI|MIDI]] stores the notes, not the sound.

## Common mistakes
- Forgetting to divide by 8 to change bits into bytes.
- Multiplying by the number of colours when you need the number of bits.
- Forgetting that stereo doubles the size.

## Links to related chapters
- [[05 Simple Notes|5 · Number systems and binary arithmetic]]: the binary behind every code.
- [[07 Simple Notes|7 · Compression, encryption and hashing]]: how to make these large files smaller.
- [[15 Simple Notes|15 · Networks and the internet]]: sending the data and checking for errors.

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 6})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 6, page: "Simple", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
