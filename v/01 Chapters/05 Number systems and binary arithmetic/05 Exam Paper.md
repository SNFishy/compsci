---
cssclasses: ["oc-paper", "oc-site", "oc-exam", "oc-xpaper"]
chapter: 5
page: "paper"
paper: "CH05"
marks: 57
type: "paper"
markscheme: "05 Mark Scheme"
chapters: [5]
tags: ["oc/paper", "oc/ch05"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 5"]]})
```

> [!tabs]
> [[05 Source Notes|Source]] [[05 Simple Notes|Simple]] [[05 Derivations|Proofs]] [[05 Flashcards|Flashcards]] [[05 Practice Questions|Questions]] **Paper** [[05 Mark Scheme|Mark scheme]] [[05 Definitions|Defs]] [[05 Equations|Eqns]] [[04 Exam Paper|◀ 4]] [[06 Exam Paper|6 ▶]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/openx", {"items": [["01 Chapters/05 Number systems and binary arithmetic/05 Mark Scheme.md", "Mark scheme", "✅"], ["06 Exam Prep/Mistake Log.md", "Log mistakes", "✍️"]], "lead": "Open"})
```

> [!paper] CH05 · Chapter paper
> **Chapter 5: Number systems and binary arithmetic**
> Time allowed: **1 hour** · Total: **57 marks**
>
> **Instructions**
> - Answer **all** the questions. The number of marks for each part is shown in brackets [ ].
> - Show your working: method marks are awarded for correct working even if the final answer is wrong.
> - All code is Python 3. Give decimals to **3 significant figures** unless the question says otherwise.
> - Put your final answer on the last line of each box. Lists: `3, 5, 8`. Binary: `0110 1010`. Program output: type exactly what is printed.
>
> When you finish, mark it with [[05 Mark Scheme]] and log your score and mistakes in [[Exam Prep]].

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/timer", {"paper": "01 Chapters/05 Number systems and binary arithmetic/05 Exam Paper.md", "code": "CH05", "mins": 60, "qs": [[1, 10], [2, 11], [3, 10], [4, 11], [5, 10], [6, 5]]})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/grades", {"code": "CH05", "paper": "01 Chapters/05 Number systems and binary arithmetic/05 Exam Paper.md", "marks": 57, "mins": 60, "chapter": 5})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/photo", {"code": "CH05", "where": "paper", "marks": 57, "ms": "01 Chapters/05 Number systems and binary arithmetic/05 Mark Scheme.md"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/xmark", {"paper": "01 Chapters/05 Number systems and binary arithmetic/05 Exam Paper.md", "ms": "01 Chapters/05 Number systems and binary arithmetic/05 Mark Scheme.md", "code": "CH05", "marks": 57})
```

<span class="xq">1</span> This question is about **converting bases**.

<span class="xp">(a)</span> Convert the hexadecimal number `12E` to denary. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> The 8-bit unsigned number `00111010` is shifted right logically by 4 places. Give the result in denary. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> The byte `11000101` is in two's complement. Convert it to denary. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Convert the denary number 124 to 8-bit unsigned binary. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(e)</span> Add the unsigned binary numbers `01101110` and `01000010`. Give the 8-bit result. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">2</span> This question is about **floating point**.

<span class="xp">(a)</span> Convert 3.75 to normalised floating point with an 8-bit mantissa and a 4-bit exponent, both in two's complement. Give the mantissa bits, then the exponent bits, separated by a comma (leave out the binary point). <span class="xm">[4]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> The number `1001.0101` is in 8-bit fixed point two's complement, with 4 bits after the binary point. Convert it to denary. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> Write $-48$ in 8-bit two's complement. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> Find `11001001` OR `11011100`. Give 8 bits. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">3</span> This question is about **errors**.

<span class="xp">(a)</span> The true value 4.02 is stored as 4. Find the relative error as a percentage of the true value, to 3 significant figures. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> A floating point number has mantissa `1.0001000` and exponent `0010`, both in two's complement. Convert it to denary. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> Work out $33 - 67$ by adding in 8-bit two's complement. Give the 8-bit result. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(d)</span> An 8-bit register holds unsigned integers. 136 is added to a register holding 243, and any ninth bit is lost. What denary value is left in the register? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">4</span> This question is about **shifts and masks**.

<span class="xp">(a)</span> Find `01111100` AND `11111110`. Give 8 bits. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(b)</span> Convert the denary number 200 to 8-bit unsigned binary. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(c)</span> The true value 7.05 is stored as 7. Find the relative error as a percentage of the true value, to 3 significant figures. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> A floating point number has mantissa `0.1011000` and exponent `1101`, both in two's complement. Convert it to denary. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(e)</span> The number `10001.001` is in 8-bit fixed point two's complement, with 3 bits after the binary point. Convert it to denary. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">5</span> This question is about **floating point**.

<span class="xp">(a)</span> A floating point number has mantissa `1.0111000` and exponent `0001`, both in two's complement. Convert it to denary. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(b)</span> Work out $31 - 62$ by adding in 8-bit two's complement. Give the 8-bit result. <span class="xm">[3]</span>

> [!answerlines|4]
>

<span class="xp">(c)</span> An 8-bit register holds unsigned integers. 209 is added to a register holding 183, and any ninth bit is lost. What denary value is left in the register? <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xp">(d)</span> Find `01011010` OR `11111110`. Give 8 bits. <span class="xm">[2]</span>

> [!answerlines|2]
>

<span class="xq">6</span> This question asks you to **explain or discuss**. Write in full sentences.

<span class="xp">(a)</span> A company must choose between fixed point and floating point numbers for a scientific simulation that uses both very small and very large values. Discuss the choice. <span class="xm">[5]</span>

> [!answerlines|6]
>

> [!pagefoot]
> [[Practice Papers|← Back to Practice Papers]] [[00 Home|⌂ Home]]
