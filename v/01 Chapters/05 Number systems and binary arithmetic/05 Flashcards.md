---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 5
page: "flashcards"
tags: ["oc/ch05", "oc/flashcards"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 5"]]})
```

> [!tabs]
> [[05 Source Notes|Source]] [[05 Simple Notes|Simple]] [[05 Derivations|Proofs]] **Flashcards** [[05 Practice Questions|Questions]] [[05 Exam Paper|Paper]] [[05 Definitions|Defs]] [[05 Equations|Eqns]] [[04 Flashcards|◀ 4]] [[06 Flashcards|6 ▶]]

# 5 · Flashcards

> [!lede]
> 87 flashcards for chapter 5. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch05/definitions
Define: Bit::A single binary digit, either 0 or 1.
Define: Nibble::A group of 4 bits, which matches one hexadecimal digit.
Define: Hexadecimal::The base 16 number system, which uses the digits 0 to 9 and A to F.
Define: Two's complement::A method of representing signed integers in which the most significant bit has a negative place value.
Define: Sign and magnitude::A method in which the first bit gives the sign and the other bits give the size of the number.
Define: Overflow::The error when a result is too large for the number of bits available.
Define: Underflow::The error when a number is too close to zero to be represented, so it is stored as zero.
Define: Fixed point::A representation in which the binary point stays at one agreed position.
Define: Floating point::A representation that stores a number as a mantissa and an exponent.
Define: Mantissa::The part of a floating point number that holds its significant digits.
Define: Exponent::The part of a floating point number that says how many places the binary point is moved.
Define: Normalised form::A floating point form in which the first two bits of the mantissa are different, giving the greatest precision.
Define: Mask::A bit pattern combined with a value by AND, OR or XOR to test or change chosen bits.
Define: Rounding error::The difference that arises when a number cannot be represented exactly and the nearest value is used.

## Name the term
#flashcards/oc/ch05/terms
Which term means: A single binary digit, either 0 or 1.::Bit
Which term means: A group of 4 bits, which matches one hexadecimal digit.::Nibble
Which term means: The base 16 number system, which uses the digits 0 to 9 and A to F.::Hexadecimal
Which term means: A method of representing signed integers in which the most significant bit has a negative place value.::Two's complement
Which term means: A method in which the first bit gives the sign and the other bits give the size of the number.::Sign and magnitude
Which term means: The error when a result is too large for the number of bits available.::Overflow
Which term means: The error when a number is too close to zero to be represented, so it is stored as zero.::Underflow
Which term means: A representation in which the binary point stays at one agreed position.::Fixed point
Which term means: A representation that stores a number as a mantissa and an exponent.::Floating point
Which term means: The part of a floating point number that holds its significant digits.::Mantissa
Which term means: The part of a floating point number that says how many places the binary point is moved.::Exponent
Which term means: A floating point form in which the first two bits of the mantissa are different, giving the greatest precision.::Normalised form
Which term means: A bit pattern combined with a value by AND, OR or XOR to test or change chosen bits.::Mask
Which term means: The difference that arises when a number cannot be represented exactly and the nearest value is used.::Rounding error

## Equations
#flashcards/oc/ch05/equations
State the formula for: Range of unsigned integers::$0 \leq x \leq 2^{n} - 1$
In $0 \leq x \leq 2^{n} - 1$, what does each symbol mean?::$n$ = number of bits, $x$ = value stored
When do you use: Range of unsigned integers?::Use to find the largest value for a register or a field of a given size.
State the formula for: Range of two's complement integers::$-2^{n-1} \leq x \leq 2^{n-1} - 1$
In $-2^{n-1} \leq x \leq 2^{n-1} - 1$, what does each symbol mean?::$n$ = number of bits, $x$ = value stored
When do you use: Range of two's complement integers?::Use to check whether a signed result has overflowed.
State the formula for: Value of a floating point number::$N = m \times 2^{e}$
In $N = m \times 2^{e}$, what does each symbol mean?::$N$ = value of the number, $m$ = mantissa read as a two's complement fraction, $e$ = exponent read as a two's complement integer
When do you use: Value of a floating point number?::Use when converting between floating point and denary.
State the formula for: Largest positive floating point number::$N_{\max} = \left(1 - 2^{-(p-1)}\right) \times 2^{\,2^{q-1} - 1}$
In $N_{\max} = \left(1 - 2^{-(p-1)}\right) \times 2^{\,2^{q-1} - 1}$, what does each symbol mean?::$p$ = bits in the mantissa, $q$ = bits in the exponent
When do you use: Largest positive floating point number?::Use for the range of a format. The smallest positive normalised number is $\tfrac12 \times 2^{-2^{q-1}}$.
State the formula for: Absolute and relative error::$E_{\text{abs}} = \lvert x - x' \rvert \qquad E_{\text{rel}} = \frac{\lvert x - x' \rvert}{\lvert x \rvert}$
In $E_{\text{abs}} = \lvert x - x' \rvert \qquad E_{\text{rel}} = \frac{\lvert x - x' \rvert}{\lvert x \rvert}$, what does each symbol mean?::$x$ = true value, $x'$ = stored value
When do you use: Absolute and relative error?::Use when judging how good an approximation is. Relative error allows a fair comparison between large and small numbers.

## Key facts
#flashcards/oc/ch05/facts
How many different patterns are there with n bits?::$2^n$.
What is the 8-bit two's complement range?::$-128$ to $127$.
How do you change the sign of a two's complement number?::Flip every bit and add 1.
What is the hex digit for 1101?::D, which is 13.
How do you know a floating point number is normalised?::The first two bits of the mantissa are different.
What does a larger mantissa improve?::Precision.
What does a larger exponent improve?::Range.
What does a logical shift left by 3 do to an unsigned number?::Multiplies it by 8, if no 1 bits are lost.
Which operation is used with a mask to clear chosen bits?::AND, with 0 in the places to clear.
Why can 0.1 not be stored exactly?::It is a recurring fraction in binary, so it must be rounded.
What is the difference between absolute and relative error?::Absolute error is the size of the difference; relative error is that difference divided by the true value.

## Explain why
#flashcards/oc/ch05/why
Why do programmers use hexadecimal instead of binary?::It is shorter, easier to read and less likely to be copied wrongly, and each hex digit converts directly to 4 bits.
Why is two's complement preferred to sign and magnitude?::Ordinary binary addition works for positive and negative numbers, and there is only one representation of zero.
Why are floating point numbers normalised?::It gives the greatest precision for the size of the mantissa and makes the representation of each number unique.
Why should two floats not be compared using `==`?::Rounding errors mean that values which should be equal can differ slightly in the last bits.
Why might a system use fixed point rather than floating point?::The arithmetic is simpler and faster, and the values are evenly spaced, so it suits cases with a small known range.

## True or false
#flashcards/oc/ch05/truefalse
True or false: A byte can hold 256 different patterns.::True. $2^8 = 256$, which gives 0 to 255 when unsigned.
True or false: Storing a number in hexadecimal takes less memory than in binary.::False. It is stored in binary either way; hex is only a shorter way to write it.
True or false: In two's complement, 11111111 represents -1.::True. $-128 + 127 = -1$.
True or false: Normalising a number changes its value.::False. The exponent is adjusted to make up for the shift, so the value stays the same.
True or false: Floating point can represent every real number within its range.::False. There are only finitely many patterns, so most real numbers are rounded.
True or false: Adding a positive and a negative number in two's complement can never cause overflow.::True. The result lies between the two numbers, so it always fits.
True or false: An arithmetic shift right keeps the sign of a two's complement number.::True. The sign bit is copied into the empty places.

## Quick questions
#flashcards/oc/ch05/mcq
What is `10110110` in two's complement as a denary number?::-74 ($-128 + 32 + 16 + 4 + 2 = -74$.)
Which hexadecimal number equals $11101001_2$?::E9 ($1110 = 14 = \text{E}$ and $1001 = 9$.)
Which mantissa is normalised?::1.0110000 (The first two bits must be different.)
What is the most negative number in 6-bit two's complement?::-32 ($-2^{6-1} = -32$.)
A format moves 2 bits from the mantissa to the exponent. What is the effect?::Greater range and less precision (The exponent controls range; the mantissa controls precision.)
An 8-bit unsigned addition gives $250 + 10$. What is left in the register?::4 ($260 - 256 = 4$, and overflow has occurred.)
Which operation sets bit 0 of a byte to 1 and leaves the others unchanged?::OR with 00000001 (OR with 1 always gives 1, and OR with 0 leaves a bit alone.)
Which value can be stored exactly in binary with 4 bits after the point?::0.8125 ($0.8125 = \frac{13}{16}$. The value $0.03125 = \frac{1}{32}$ would need a fifth bit.)

## Cause and effect
#flashcards/oc/ch05/cause
What does this lead to: Bits are moved from the mantissa to the exponent?::Range increases and precision decreases.
What does this lead to: Two large positive numbers are added in two's complement and the result starts with 1?::Signed overflow has occurred.
What does this lead to: A very small result is less than the smallest number available?::Underflow occurs and it is stored as 0.
What does this lead to: A fraction such as 0.1 is stored in binary?::It is rounded, which gives a small error.
What does this lead to: Many rounded values are added in a loop?::The errors build up and the total may differ from the exact answer.
What does this lead to: A mantissa is shifted 2 places left during normalisation?::The exponent must be reduced by 2.

## Common mistakes
#flashcards/oc/ch05/mistakes
What is wrong with: "11111111 in 8-bit two's complement is -127."::It is $-128 + 127 = -1$. The pattern for $-127$ is 10000001.
What is wrong with: "To normalise 0.0011, shift left 2 places and add 2 to the exponent."::Shifting the mantissa left makes it larger, so the exponent must go down by 2.
What is wrong with: "More bits for the exponent means more accurate numbers."::It means a greater range. Accuracy comes from the mantissa.
What is wrong with: "A carry out of the last column always means signed overflow."::The final carry is discarded in two's complement. Overflow is shown by a wrong sign.
What is wrong with: "8 bits can store values up to 256."::The largest unsigned value is 255, as one of the 256 patterns is used for 0.

## Sequences
#flashcards/oc/ch05/order
Put in order: Converting a negative denary integer to two's complement::Ignore the minus sign and convert the size to binary → Pad with zeros on the left to the full number of bits → Flip every bit → Add 1 → Check by adding the place values with the first one negative
Put in order: Adding two floating point numbers::Compare the two exponents → Shift the mantissa of the number with the smaller exponent to the right → Set both exponents to the larger one → Add the mantissas → Normalise the result and adjust the exponent

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
