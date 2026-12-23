---
cssclasses: ["oc-page", "oc-refcards", "oc-site", "oc-book"]
chapter: 6
page: "eqns"
tags: ["oc/ch06", "oc/equations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 6"]]})
```

> [!tabs]
> [[06 Source Notes|Source]] [[06 Simple Notes|Simple]] [[06 Derivations|Proofs]] [[06 Flashcards|Flashcards]] [[06 Practice Questions|Questions]] [[06 Exam Paper|Paper]] [[06 Definitions|Defs]] **Eqns** [[05 Equations|◀ 5]] [[07 Equations|7 ▶]]

# 6 · Equations

> [!hero] Chapter 6: Text, images and sound as data

> [!lede]
> Chapter 6: Text, images and sound as data

> [!about]- How this page works
> All chapters together: [[All Equations]].

## Equations this chapter

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/reference", {kind: "Equations", chapter: true})
```

### Size of a bitmap
$$ S = w \times h \times d $$
where $S$ = size in bits, $w$ = width in pixels, $h$ = height in pixels, $d$ = colour depth in bits
Use for the smallest possible file size before metadata and compression. Divide by 8 for bytes.

### Number of colours
$$ C = 2^{d} $$
where $C$ = number of colours available, $d$ = colour depth in bits
Use in reverse, $d = \lceil \log_2 C \rceil$, to find the bits needed for a given number of colours.

### Size of a sound recording
$$ S = f \times b \times t \times c $$
where $S$ = size in bits, $f$ = sample rate in Hz, $b$ = sample resolution in bits, $t$ = time in seconds, $c$ = number of channels
Use for uncompressed sound. Stereo has 2 channels.

### Nyquist's theorem
$$ f_s \geq 2 f_{\max} $$
where $f_s$ = sample rate, $f_{\max}$ = highest frequency in the sound
Use to choose a sample rate that keeps all the frequencies wanted.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
