---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 6
page: "questions"
tags: ["oc/ch06", "oc/questions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 6"]]})
```

> [!tabs]
> [[06 Source Notes|Source]] [[06 Simple Notes|Simple]] [[06 Derivations|Proofs]] [[06 Flashcards|Flashcards]] **Questions** [[06 Exam Paper|Paper]] [[06 Definitions|Defs]] [[06 Equations|Eqns]] [[05 Practice Questions|◀ 5]] [[07 Practice Questions|7 ▶]]

# 6 · Practice Questions

> [!lede]
> 30 questions for chapter 6

> [!about]- How this page works
> 16 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 6})
```

> [!list]- Show all 30 questions as one long list (for searching or printing)
> ### Question 6-1
> Calculate the size in kB (1 kB = 1000 bytes) of a 640 by 400 pixel image with a colour depth of 24 bits. Show your working. [3]
>
> > [!mine]- Mark scheme
> > - $640 \times 400 = 256\,000$ pixels ✓
> > - $256\,000 \times 24 = 6\,144\,000$ bits ✓
> > - $\div 8 \div 1000 = 768$ kB ✓
>
>
> ### Question 6-2
> Compare bitmap and vector graphics. [4]
>
> > [!mine]- Mark scheme
> > - Bitmaps store the colour of each pixel while vectors store the properties of shapes ✓
> > - Bitmaps pixelate when enlarged while vectors stay sharp ✓
> > - Vector files are usually smaller for simple images ✓
> > - Bitmaps suit photographs while vectors suit logos and diagrams ✓
>
>
> ### Question 6-3
> Describe how an analogue sound is converted into digital form. [4]
>
> > [!mine]- Mark scheme
> > - A microphone turns the sound into an electrical signal ✓
> > - The ADC measures the amplitude at regular intervals ✓
> > - Each measurement is rounded to the nearest available level ✓
> > - The level is stored as a binary number ✓
>
>
> ### Question 6-4
> State two limits of using a single parity bit to check transmitted data. [2]
>
> > [!mine]- Mark scheme
> > - An even number of flipped bits is not detected ✓
> > - It cannot show which bit is wrong, so the error cannot be corrected ✓
>
>
> ### Question 6-5
> Why does a logo usually suit a vector format? [3]
>
> > [!mine]- Model answer
> > It is made of simple shapes, the file is small, and it can be scaled to any size without losing quality.
>
>
> ### Question 6-6
> Why is CD sound sampled at 44,100 Hz? [2]
>
> > [!mine]- Model answer
> > People can hear up to about 20,000 Hz, and the sample rate must be at least twice the highest frequency.
>
>
> ### Question 6-7
> Why must a bitmap file contain metadata? [2]
>
> > [!mine]- Model answer
> > The program needs the width, height and colour depth to turn the stream of bits back into rows of coloured pixels.
>
>
> ### Question 6-8
> Why can a parity bit not be used to correct an error? [2]
>
> > [!mine]- Model answer
> > It shows only that an odd number of bits has changed, not which one.
>
>
> ### Question 6-9
> Why does raising the sample resolution improve quality? [2]
>
> > [!mine]- Model answer
> > There are more levels available, so each stored value is closer to the true amplitude.
>
>
> ### Question 6-10
> True or false? Unicode uses the same codes as ASCII for its first 128 characters. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** This keeps older ASCII text readable.
>
>
> ### Question 6-11
> True or false? A colour depth of 8 bits gives 8 colours. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It gives $2^8 = 256$ colours.
>
>
> ### Question 6-12
> True or false? Increasing the sample rate makes the file larger. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** More samples are stored for each second.
>
>
> ### Question 6-13
> True or false? MIDI files can store a recording of someone speaking. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** MIDI stores note events only. Speech has to be sampled.
>
>
> ### Question 6-14
> True or false? Majority voting can correct a single flipped bit in a group of three. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** The other two copies outvote the wrong one.
>
>
> ### Question 6-15
> True or false? Enlarging a vector graphic makes its file much larger. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** Only the numbers describing the size change, so the file stays about the same.
>
>
> ### Question 6-16
> True or false? One kilobyte in the decimal system is 1000 bytes. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** The kibibyte is the unit of 1024 bytes.
>
>
> ### Question 6-17
> An image is 500 by 200 pixels and uses 2 different colours. Find the size of the pixel data in bytes, using as few bits per pixel as possible. [3]
>
> > [!mine]- Worked answer
> > $2^1 = 2$, so 1 bit per pixel.
> > $500 \times 200 \times 1 = 100000$ bits.
> > Divide by 8: 12500 bytes.
> > **Answer: $12{,}500$**
>
>
> ### Question 6-18
> An image uses 457 different colours. What is the smallest colour depth, in bits, that will do? [2]
>
> > [!mine]- Worked answer
> > $2^{8} = 256$ is too few.
> > $2^{9} = 512$ is enough.
> > So 9 bits per pixel.
> > **Answer: $9$**
>
>
> ### Question 6-19
> A stereo sound lasting 90 seconds is sampled at 8000 Hz with 8 bits per sample. Find its uncompressed size in bytes. [3]
>
> > [!mine]- Worked answer
> > Samples per channel: $8000 \times 90 = 720000$.
> > Bits: $720000 \times 8 \times 2 = 11520000$.
> > Divide by 8: 1440000 bytes.
> > **Answer: $1{,}440{,}000$**
>
>
> ### Question 6-20
> An 18 MB file is sent over a link running at 10 Mbit/s. How many seconds does it take? Use 1 MB $= 10^6$ bytes, 1 Mbit $= 10^6$ bits, and ignore any extra data sent. [2]
>
> > [!mine]- Worked answer
> > Size in megabits: $18 \times 8 = 144$.
> > $144 \div 10 = 14.4$ seconds.
> > **Answer: $14.4$**
>
>
> ### Question 6-21
> The 7 data bits `1111101` are to be sent with odd parity, with the parity bit placed at the front. Write the 8 bits sent. [2]
>
> > [!mine]- Worked answer
> > The number of 1s in the data is 6.
> > The total must be odd, so the parity bit is 1.
> > The byte is 11111101.
> > **Answer: $\texttt{11111101}$**
>
>
> ### Question 6-22
> Data is sent with majority voting, each bit being sent three times in a row. The receiver gets `111 010 100 111 010`. What 5 bits of data does it accept? [2]
>
> > [!mine]- Worked answer
> > In each group of three, take the bit that occurs most often.
> > Groups 2, 3, 5 contain an error that is corrected.
> > The data is 10010.
> > **Answer: $\texttt{10010}$**
>
>
> ### Question 6-23
> The ASCII code for `0` is 48. What is the code, in denary, for `7`? [1]
>
> > [!mine]- Worked answer
> > `7` comes 7 places after `0`.
> > $48 + 7 = 55$.
> > **Answer: $55$**
>
>
> ### Question 6-24
> The first 12 digits of an ISBN-13 are `978007485401`. The digits are multiplied by 1, 3, 1, 3 and so on from the left, and added up. The check digit brings the total up to a multiple of 10. Find the check digit. [3]
>
> > [!mine]- Worked answer
> > Digits multiplied by 1 add up to 26.
> > Digits multiplied by 3 add up to 27, giving $81$.
> > The total is 107, and $107 \operatorname{MOD} 10 = 7$.
> > The check digit is 3.
> > **Answer: $3$**
>
>
> ### Question 6-25
> A sound is sampled at 14200 Hz. By Nyquist's theorem, what is the highest frequency in Hz that can be captured? [1]
>
> > [!mine]- Worked answer
> > The highest frequency is half the sample rate.
> > $14200 \div 2 = 7100$ Hz.
> > **Answer: $7{,}100$**
>
>
> ### Question 6-26
> An image is 1200 by 600 pixels with a colour depth of 1 bit. Find the size of the pixel data in bytes. [3]
>
> > [!mine]- Worked answer
> > $1200 \times 600 = 720000$ pixels.
> > $720000 \times 1 = 720000$ bits.
> > Divide by 8: 90000 bytes.
> > **Answer: $90{,}000$**
>
>
> ### Question 6-27
> An image uses 734 different colours. What is the smallest colour depth, in bits, that will do? [2]
>
> > [!mine]- Worked answer
> > $2^{9} = 512$ is too few.
> > $2^{10} = 1024$ is enough.
> > So 10 bits per pixel.
> > **Answer: $10$**
>
>
> ### Question 6-28
> A mono sound lasting 5 seconds is sampled at 44100 Hz with 16 bits per sample. Find its uncompressed size in bytes. [3]
>
> > [!mine]- Worked answer
> > Samples per channel: $44100 \times 5 = 220500$.
> > Bits: $220500 \times 16 = 3528000$.
> > Divide by 8: 441000 bytes.
> > **Answer: $441{,}000$**
>
>
> ### Question 6-29
> A 31 MB file is sent over a link running at 5 Mbit/s. How many seconds does it take? Use 1 MB $= 10^6$ bytes, 1 Mbit $= 10^6$ bits, and ignore any extra data sent. [2]
>
> > [!mine]- Worked answer
> > Size in megabits: $31 \times 8 = 248$.
> > $248 \div 5 = 49.6$ seconds.
> > **Answer: $49.6$**
>
>
> ### Question 6-30
> The 7 data bits `0000000` are to be sent with odd parity, with the parity bit placed at the front. Write the 8 bits sent. [2]
>
> > [!mine]- Worked answer
> > The number of 1s in the data is 0.
> > The total must be odd, so the parity bit is 1.
> > The byte is 10000000.
> > **Answer: $\texttt{10000000}$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
