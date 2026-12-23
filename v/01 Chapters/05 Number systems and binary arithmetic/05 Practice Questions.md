---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 5
page: "questions"
tags: ["oc/ch05", "oc/questions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 5"]]})
```

> [!tabs]
> [[05 Source Notes|Source]] [[05 Simple Notes|Simple]] [[05 Derivations|Proofs]] [[05 Flashcards|Flashcards]] **Questions** [[05 Exam Paper|Paper]] [[05 Definitions|Defs]] [[05 Equations|Eqns]] [[04 Practice Questions|◀ 4]] [[06 Practice Questions|6 ▶]]

# 5 · Practice Questions

> [!lede]
> 30 questions for chapter 5

> [!about]- How this page works
> 16 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 5})
```

> [!list]- Show all 30 questions as one long list (for searching or printing)
> ### Question 5-1
> Convert $-38$ to 8-bit two's complement, showing your method. [3]
>
> > [!mine]- Mark scheme
> > - $38 = 00100110$ ✓
> > - Flip the bits: $11011001$ ✓
> > - Add 1: $11011010$ ✓
>
>
> ### Question 5-2
> Compare fixed point and floating point representation, using the same number of bits. [4]
>
> > [!mine]- Mark scheme
> > - Floating point can represent a greater range ✓
> > - Fixed point has a constant gap between values, while floating point gaps grow with size ✓
> > - Fixed point arithmetic is simpler and faster ✓
> > - Floating point needs a mantissa and exponent, while fixed point has the point in one agreed place ✓
>
>
> ### Question 5-3
> State how you can tell that a floating point number is normalised, and explain two benefits of normalising. [3]
>
> > [!mine]- Mark scheme
> > - The first two bits of the mantissa are different ✓
> > - It gives the maximum precision for the mantissa size ✓
> > - Each number has only one representation ✓
>
>
> ### Question 5-4
> Describe the difference between overflow and underflow. [2]
>
> > [!mine]- Mark scheme
> > - Overflow is when a number is too large in size to be represented ✓
> > - Underflow is when a number is too close to zero to be represented ✓
>
>
> ### Question 5-5
> Why do programmers use hexadecimal instead of binary? [3]
>
> > [!mine]- Model answer
> > It is shorter, easier to read and less likely to be copied wrongly, and each hex digit converts directly to 4 bits.
>
>
> ### Question 5-6
> Why is two's complement preferred to sign and magnitude? [2]
>
> > [!mine]- Model answer
> > Ordinary binary addition works for positive and negative numbers, and there is only one representation of zero.
>
>
> ### Question 5-7
> Why are floating point numbers normalised? [2]
>
> > [!mine]- Model answer
> > It gives the greatest precision for the size of the mantissa and makes the representation of each number unique.
>
>
> ### Question 5-8
> Why should two floats not be compared using `==`? [2]
>
> > [!mine]- Model answer
> > Rounding errors mean that values which should be equal can differ slightly in the last bits.
>
>
> ### Question 5-9
> Why might a system use fixed point rather than floating point? [2]
>
> > [!mine]- Model answer
> > The arithmetic is simpler and faster, and the values are evenly spaced, so it suits cases with a small known range.
>
>
> ### Question 5-10
> True or false? A byte can hold 256 different patterns. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** $2^8 = 256$, which gives 0 to 255 when unsigned.
>
>
> ### Question 5-11
> True or false? Storing a number in hexadecimal takes less memory than in binary. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It is stored in binary either way; hex is only a shorter way to write it.
>
>
> ### Question 5-12
> True or false? In two's complement, 11111111 represents -1. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** $-128 + 127 = -1$.
>
>
> ### Question 5-13
> True or false? Normalising a number changes its value. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** The exponent is adjusted to make up for the shift, so the value stays the same.
>
>
> ### Question 5-14
> True or false? Floating point can represent every real number within its range. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** There are only finitely many patterns, so most real numbers are rounded.
>
>
> ### Question 5-15
> True or false? Adding a positive and a negative number in two's complement can never cause overflow. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** The result lies between the two numbers, so it always fits.
>
>
> ### Question 5-16
> True or false? An arithmetic shift right keeps the sign of a two's complement number. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** The sign bit is copied into the empty places.
>
>
> ### Question 5-17
> Convert the unsigned binary number `11011000` to denary. [2]
>
> > [!mine]- Worked answer
> > Add the column values where there is a 1: $128 + 64 + 16 + 8$.
> > The total is 216.
> > **Answer: $216$**
>
>
> ### Question 5-18
> Convert the denary number 95 to hexadecimal. [2]
>
> > [!mine]- Worked answer
> > $95 \div 16 = 5$ remainder 15 (F).
> > $5 \div 16 = 0$ remainder 5 (5).
> > Read the remainders from last to first: 5F.
> > **Answer: $\texttt{5F}$**
>
>
> ### Question 5-19
> The byte `11010001` is in two's complement. Convert it to denary. [2]
>
> > [!mine]- Worked answer
> > The first column is worth $-128$.
> > $-128 + 64 + 16 + 1$.
> > The value is $-47$.
> > **Answer: $-47$**
>
>
> ### Question 5-20
> Add the unsigned binary numbers `01001111` and `00111011`. Give the 8-bit result. [2]
>
> > [!mine]- Worked answer
> > Add from the right, using $1 + 1 = 10$ and $1 + 1 + 1 = 11$ and carrying as needed.
> > Check in denary: $79 + 59 = 138$.
> > The result is 10001010.
> > **Answer: $\texttt{10001010}$**
>
>
> ### Question 5-21
> Work out $12 - 97$ by adding in 8-bit two's complement. Give the 8-bit result. [3]
>
> > [!mine]- Worked answer
> > $12$ is 00001100.
> > $-97$ is 10011111.
> > Add them and ignore any ninth bit: 10101011, which is $-85$.
> > **Answer: $\texttt{10101011}$**
>
>
> ### Question 5-22
> An 8-bit register holds unsigned integers. 171 is added to a register holding 163, and any ninth bit is lost. What denary value is left in the register? [2]
>
> > [!mine]- Worked answer
> > $163 + 171 = 334$, which is more than 255, so overflow occurs.
> > The lost bit is worth 256: $334 - 256 = 78$.
> > **Answer: $78$**
>
>
> ### Question 5-23
> Find `11001101` OR `01110111`. Give 8 bits. [2]
>
> > [!mine]- Worked answer
> > OR gives 1 where at least one bit is 1, column by column.
> > The result is 11111111.
> > **Answer: $\texttt{11111111}$**
>
>
> ### Question 5-24
> The 8-bit unsigned number `00101100` is shifted left logically by 1 place. Give the result in denary. [2]
>
> > [!mine]- Worked answer
> > The number is 44.
> > Shifting left by 1 multiplies by $2^1 = 2$ (no 1 is lost).
> > $44 \times 2 = 88$.
> > **Answer: $88$**
>
>
> ### Question 5-25
> Write 1.5625 in 8-bit fixed point two's complement, with 4 bits after the binary point. Give the 8 bits without the point. [3]
>
> > [!mine]- Worked answer
> > Multiply by $2^4$: $1.5625 \times 16 = 25$.
> > Write 25 in 8-bit two's complement: 00011001.
> > **Answer: $\texttt{00011001}$**
>
>
> ### Question 5-26
> A floating point number has mantissa `0.1001000` and exponent `1101`, both in two's complement. Convert it to denary. [3]
>
> > [!mine]- Worked answer
> > The exponent is -3.
> > The mantissa is 0.5625.
> > $0.5625 \times 2^{-3} = 0.0703125$.
> > **Answer: $0.0703125$**
>
>
> ### Question 5-27
> Convert -7.5 to normalised floating point with an 8-bit mantissa and a 4-bit exponent, both in two's complement. Give the mantissa bits, then the exponent bits, separated by a comma (leave out the binary point). [4]
>
> > [!mine]- Worked answer
> > Move the binary point until the number is between 0.5 and 1 in size (or exactly $-1$): $-7.5 = -0.9375 \times 2^{3}$.
> > The mantissa -0.9375 in 8-bit two's complement is 1.0001000.
> > The exponent 3 is 0011.
> > The answer is 10001000, 0011.
> > **Answer: $\texttt{10001000,\ 0011}$**
>
>
> ### Question 5-28
> A floating point number has mantissa `1.1100001` and exponent `0011`, both in two's complement. Normalise it. Give the new mantissa bits, then the new exponent bits, separated by a comma (leave out the binary point). [3]
>
> > [!mine]- Worked answer
> > The first two bits of the mantissa must be different.
> > Shift the mantissa left 2 places: 1.0000100.
> > Reduce the exponent by 2: $3 - 2 = 1$, which is 0001.
> > The answer is 10000100, 0001.
> > **Answer: $\texttt{10000100,\ 0001}$**
>
>
> ### Question 5-29
> A floating point format has a 4-bit mantissa and a 3-bit exponent, both in two's complement. What is the largest positive number it can represent? [3]
>
> > [!mine]- Worked answer
> > The largest mantissa is 0.111, which is $0.875$.
> > The largest exponent is $2^{2} - 1 = 3$.
> > $0.875 \times 2^{3} = 7$.
> > **Answer: $7$**
>
>
> ### Question 5-30
> 8.39 is stored in binary with 2 bits after the point, rounded to the nearest value available. What is the absolute error? [3]
>
> > [!mine]- Worked answer
> > Values are $1 \div 4 = 0.25$ apart.
> > The nearest to 8.39 is 8.5.
> > Absolute error: 0.11.
> > **Answer: $0.11$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
