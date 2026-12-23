---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 6
page: "paper"
paper: "CH06"
marks: 56
type: "paper"
markscheme: "06 Mark Scheme"
chapters: [6]
tags: ["oc/paper", "oc/ch06"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 6"]]})
```

> [!tabs]
> [[06 Source Notes|Source]] [[06 Simple Notes|Simple]] [[06 Derivations|Proofs]] [[06 Flashcards|Flashcards]] [[06 Practice Questions|Questions]] **Paper** [[06 Mark Scheme|Mark scheme]] [[06 Definitions|Defs]] [[06 Equations|Eqns]] [[05 Exam Paper|◀ 5]] [[07 Exam Paper|7 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/06 Text, images and sound as data/06 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH06 · Chapter paper
> **Chapter 6: Text, images and sound as data**
> Time allowed: **1 hour** · Total: **56 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[06 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/06 Text, images and sound as data/06 Exam Paper.md", "code": "CH06", "mins": 60, "qs": [[1, 10], [2, 10], [3, 10], [4, 10], [5, 11], [6, 5]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH06", "paper": "01 Chapters/06 Text, images and sound as data/06 Exam Paper.md", "marks": 56, "mins": 60, "chapter": 6})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH06", "where": "paper", "marks": 56, "ms": "01 Chapters/06 Text, images and sound as data/06 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/06 Text, images and sound as data/06 Exam Paper.md", "ms": "01 Chapters/06 Text, images and sound as data/06 Mark Scheme.md", "code": "CH06", "marks": 56})
```

<span class="xq">1</span> This question is about **bitmap size**.

<span class="xp">(a)</span> An image is 1000 by 300 pixels and uses 16 different colours. Find the size of the pixel data in bytes, using as few bits per pixel as possible. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Data is sent with majority voting, each bit being sent three times in a row. The receiver gets `010 111 111 111 000`. What 5 bits of data does it accept? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> An image uses 589 different colours. What is the smallest colour depth, in bits, that will do? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> The first 12 digits of an ISBN-13 are `978707676685`. The digits are multiplied by 1, 3, 1, 3 and so on from the left, and added up. The check digit brings the total up to a multiple of 10. Find the check digit. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">2</span> This question is about **parity**.

<span class="xp">(a)</span> The 7 data bits `1100011` are to be sent with even parity, with the parity bit placed at the front. Write the 8 bits sent. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Data is sent with majority voting, each bit being sent three times in a row. The receiver gets `101 010 111 000 111`. What 5 bits of data does it accept? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> A 54 MB file is sent over a link running at 20 Mbit/s. How many seconds does it take? Use 1 MB $= 10^6$ bytes, 1 Mbit $= 10^6$ bits, and ignore any extra data sent. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> The highest frequency in a sound is 7000 Hz. By Nyquist's theorem, what is the lowest suitable sample rate in Hz? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> An image is 500 by 800 pixels and uses 4 different colours. Find the size of the pixel data in bytes, using as few bits per pixel as possible. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xq">3</span> This question is about **nyquist's theorem**.

<span class="xp">(a)</span> The highest frequency in a sound is 2100 Hz. By Nyquist's theorem, what is the lowest suitable sample rate in Hz? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> An image is 400 by 200 pixels and uses 256 different colours. Find the size of the pixel data in bytes, using as few bits per pixel as possible. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> The 7 data bits `0101011` are to be sent with odd parity, with the parity bit placed at the front. Write the 8 bits sent. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A 17 MB file is sent over a link running at 2 Mbit/s. How many seconds does it take? Use 1 MB $= 10^6$ bytes, 1 Mbit $= 10^6$ bits, and ignore any extra data sent. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> Data is sent with majority voting, each bit being sent three times in a row. The receiver gets `100 000 100 000 011`. What 5 bits of data does it accept? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **colour depth**.

<span class="xp">(a)</span> An image uses 2021 different colours. What is the smallest colour depth, in bits, that will do? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> The 7 data bits `1000000` are to be sent with odd parity, with the parity bit placed at the front. Write the 8 bits sent. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> The ASCII code for `A` is 65. What is the code, in denary, for `R`? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A mono sound lasting 5 seconds is sampled at 8000 Hz with 16 bits per sample. Find its uncompressed size in bytes. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> Data is sent with majority voting, each bit being sent three times in a row. The receiver gets `100 111 000 110 111`. What 5 bits of data does it accept? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **check digits**.

<span class="xp">(a)</span> The first 12 digits of an ISBN-13 are `978414205752`. The digits are multiplied by 1, 3, 1, 3 and so on from the left, and added up. The check digit brings the total up to a multiple of 10. Find the check digit. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> An image is 800 by 480 pixels with a colour depth of 24 bits. Find the size of the pixel data in bytes. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Data is sent with majority voting, each bit being sent three times in a row. The receiver gets `001 100 111 111 000`. What 5 bits of data does it accept? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> The highest frequency in a sound is 20600 Hz. By Nyquist's theorem, what is the lowest suitable sample rate in Hz? <span class="xm">[1]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> An image uses 185 different colours. What is the smallest colour depth, in bits, that will do? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A radio station wants to store its archive of interviews and music. Discuss how it should choose the sample rate, the sample resolution and the number of channels. <span class="xm">[5]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
