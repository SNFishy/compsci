---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 5
page: "source"
tags: ["oc/ch05", "oc/source"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 5"]]})
```

> [!tabs]
> **Source** [[05 Simple Notes|Simple]] [[05 Derivations|Proofs]] [[05 Flashcards|Flashcards]] [[05 Practice Questions|Questions]] [[05 Exam Paper|Paper]] [[05 Definitions|Defs]] [[05 Equations|Eqns]] [[04 Source Notes|◀ 4]] [[06 Source Notes|6 ▶]]

# 5 · Number systems and binary arithmetic

> [!lede]
> The full notes for chapter 5, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 5 · Source Notes
> Written for this site from the AQA and OCR A-level Computer Science specifications; read alongside *Dive Into Systems* (Matthews, Newhall, Webb) and Isaac Computer Science, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 5, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 5})
```

## Contents
[[#5.1 Binary, denary and hexadecimal|5.1]] · [[#5.2 Adding and multiplying in binary|5.2]] · [[#5.3 Negative integers|5.3]] · [[#5.4 Shifts and masks|5.4]] · [[#5.5 Fixed point fractions|5.5]] · [[#5.6 Floating point and normalisation|5.6]] · [[#5.7 Precision, range and error|5.7]]

## 5.1 Binary, denary and hexadecimal

> [!sec]- Read 5.1
> Denary (base 10) uses ten digits and columns worth powers of 10. **Binary** is base 2, so it uses the digits 0 and 1 and each column is worth twice the one to its right. **Hexadecimal** is base 16 and uses the digits 0 to 9 and then A to F for the values 10 to 15.
>
> One **bit** is a single binary digit, a **byte** is 8 bits, and a **nibble** is 4 bits. One nibble has 16 patterns, so it matches exactly one hex digit. That makes conversion between binary and hex quick: split into nibbles from the right and convert each one.
>
> | Binary | Hex | Denary |
> |---|---|---|
> | 0000 1010 | 0A | 10 |
> | 0001 1111 | 1F | 31 |
> | 1100 0101 | C5 | 197 |
> | 1111 1111 | FF | 255 |
>
> > [!example] Converting 197 to binary and hex
> > Take the largest powers of 2: $197 - 128 = 69$, then $69 - 64 = 5$, then $5 - 4 = 1$, then $1 - 1 = 0$.
> > The columns used are 128, 64, 4 and 1, so $197 = 11000101_2$.
> > Nibbles: $1100 = 12 = \text{C}$ and $0101 = 5$, so $197 = \text{C5}_{16}$.
> > Check: $12 \times 16 + 5 = 197$.
>
> People use hex for memory addresses, colour codes and MAC addresses, because it is shorter and easier to read and copy than binary. The computer itself still stores binary, so hex saves no storage.
>
> With $n$ bits there are $2^n$ patterns. As **unsigned integers** they run from 0 to $2^n - 1$, so 8 bits give 0 to 255. AQA also expects the names of number sets: natural $\mathbb{N}$, integer $\mathbb{Z}$, rational $\mathbb{Q}$ and real $\mathbb{R}$. An irrational number such as $\sqrt{2}$ can never be written as a fraction.


## 5.2 Adding and multiplying in binary

> [!sec]- Read 5.2
> Binary addition uses four facts: $0+0=0$, $0+1=1$, $1+1=10$ (write 0, carry 1) and $1+1+1=11$ (write 1, carry 1).
>
> > [!example] 01011011 + 00101110
> > Working from the right, the column results are 1, 0, 0, 1, 0, 0, 0, 1 with carries where needed.
> > The answer is $10001001_2$.
> > Check in denary: $91 + 46 = 137$ and $10001001_2 = 128 + 8 + 1 = 137$.
>
> **Overflow** happens when the result of a calculation is too large to be stored in the number of bits available. In 8-bit unsigned arithmetic, $200 + 100 = 300$ needs 9 bits. The ninth bit is lost, leaving $300 - 256 = 44$, and the processor sets a flag in the status register.
>
> Multiplication is done by adding shifted copies. For $1011 \times 110$, there is no copy for the units bit 0, a copy shifted one place ($10110$) for the 2s bit and a copy shifted two places ($101100$) for the 4s bit. The sum is $1000010_2$, and in denary $11 \times 6 = 66$.
>
> ```python
> def add8(a, b):
>     total = a + b
>     return total % 256, total > 255    # result and overflow flag
>
> print(add8(91, 46))     # (137, False)
> print(add8(200, 100))   # (44, True)
> print(format(0b1011 * 0b110, "b"), format(197, "X"))   # 1000010 C5
> ```


## 5.3 Negative integers

> [!sec]- Read 5.3
> **Two's complement** represents negative numbers by giving the most significant bit a negative place value. In 8 bits the columns are worth $-128, 64, 32, 16, 8, 4, 2, 1$. If the first bit is 1 the number is negative, and the range for $n$ bits is $-2^{n-1}$ to $2^{n-1} - 1$, which is $-128$ to $127$ for 8 bits.
>
> > [!example] Writing -45 in 8-bit two's complement
> > Write $+45$: `00101101`.
> > Flip every bit: `11010010`.
> > Add 1: `11010011`.
> > Check: $-128 + 64 + 16 + 2 + 1 = -45$.
>
> To subtract, add the negative: $A - B = A + (-B)$, and throw away any carry out of the leftmost column. For example, $60 - 45$ is $00111100 + 11010011 = 1\,00001111$, and dropping the ninth bit gives $00001111 = 15$. The same adder circuit therefore does both jobs.
>
> Signed overflow is different from a carry. It has happened when two numbers with the same sign give a result with the opposite sign, such as $100 + 50$, which gives $-106$ in 8 bits.
>
> **Sign and magnitude** is an older method in which the first bit shows the sign and the remaining bits show the size. It is needed for OCR but not for AQA. It has two versions of zero, its 8-bit range is $-127$ to $127$, and ordinary binary addition does not work on it, which is why integers use two's complement.
>
> ```python
> def twos(n, bits=8):
>     return format(n % 2 ** bits, "0" + str(bits) + "b")
>
> def value(pattern):
>     n = int(pattern, 2)
>     return n - 2 ** len(pattern) if pattern[0] == "1" else n
>
> print(twos(-45), value("11010011"), value("10000000"))   # 11010011 -45 -128
> ```


## 5.4 Shifts and masks

> [!sec]- Read 5.4
> OCR includes bitwise operations. A **logical shift** moves every bit left or right by a number of places and fills the empty places with 0. Shifting an unsigned number left by $k$ places multiplies it by $2^k$, as long as no 1 falls off the end. Shifting right by $k$ places divides by $2^k$ and drops the remainder.
>
> An **arithmetic shift** right copies the sign bit into the empty places, so that negative two's complement numbers keep their sign. For example, $11110100$ is $-12$, and an arithmetic shift right by 2 gives $11111101$, which is $-3$.
>
> A **mask** is a bit pattern combined with a value to change or test chosen bits:
>
> | Aim | Operation | Mask bit |
> |---|---|---|
> | Keep or test a bit | AND | 1 to keep, 0 to clear |
> | Set a bit to 1 | OR | 1 to set, 0 to leave |
> | Flip a bit | XOR | 1 to flip, 0 to leave |
>
> ```python
> x = 0b10110110
> print(format(x & 0b00001111, "08b"))   # 00000110   keep the low nibble
> print(format(x | 0b00000001, "08b"))   # 10110111   set bit 0
> print(format(x ^ 0b11111111, "08b"))   # 01001001   flip every bit
> print(13 << 2, 13 >> 2)                # 52 3
> ```
>
> Applying the same XOR mask twice gives back the original value, which is the basis of the Vernam cipher in chapter 7.


## 5.5 Fixed point fractions

> [!sec]- Read 5.5
> Columns to the right of the binary point are worth $\frac12, \frac14, \frac18$ and so on. In a **fixed point** number the binary point stays at one agreed position, so a set number of bits is used for the whole part and the rest for the fraction. The point itself is not stored.
>
> > [!example] 8 bits with 4 after the point
> > `0101.1010` is $4 + 1 + 0.5 + 0.125 = 5.625$.
> > In two's complement, `1010.1100` is $-8 + 2 + 0.5 + 0.25 = -5.25$.
> > To write $6.375$: $6 = 0110$ and $0.375 = 0.25 + 0.125 = .0110$, giving `0110.0110`.
>
> To convert a denary fraction, multiply it by 2 again and again and read off the whole-number parts. For 0.375 that gives 0.75, then 1.5, then 1.0, so the bits are 0, 1, 1.
>
> Moving the point changes the balance. More bits after the point give better precision, and fewer bits before it give a smaller range. With 4 bits after the point, values are $\frac{1}{16}$ apart, and with unsigned 8 bits the largest value is $15.9375$.
>
> Some numbers never fit. The fraction $0.1$ is a recurring pattern in binary, $0.0001100110011\ldots$, so it is rounded however many bits there are. Only fractions whose denominator is a power of 2 can be stored exactly.


## 5.6 Floating point and normalisation

> [!sec]- Read 5.6
> A **floating point** number is stored in two parts, like standard form. The **mantissa** holds the significant digits and the **exponent** says how many places the binary point moves. At A-level both are in two's complement, the point in the mantissa comes after the first bit, and the value is $m \times 2^e$.
>
> > [!example] Reading a floating point number (8-bit mantissa, 4-bit exponent)
> > Mantissa `0.1011000`, exponent `0011`.
> > The exponent is 3, so move the point 3 places right: `0101.1000`.
> > The value is $4 + 1 + 0.5 = 5.5$.
> > For `1.0100000` with exponent `0010`: the mantissa is $-1 + 0.25 = -0.75$, so the value is $-0.75 \times 4 = -3$.
>
> A number is in **normalised form** when the first two bits of the mantissa are different: `0.1` for a positive number and `1.0` for a negative number. Normalising removes wasted leading bits, so it gives the most precision for the mantissa size, and it means that each number has only one representation.
>
> To normalise, shift the mantissa left until the first two bits differ, and take 1 from the exponent for each place moved. So `0.0001101` with exponent `0101` (5) moves 3 places to become `0.1101000` with exponent `0010` (2). Both are $3.25$.
>
> For OCR you may need to add two floating point numbers. First make the exponents equal by shifting the mantissa of the number with the smaller exponent to the right, then add the mantissas, then normalise. For example, `0.1010000` with exponent 3 (which is 5) plus `0.1100000` with exponent 1 (which is 1.5): the second becomes `0.0011000` with exponent 3, the sum is `0.1101000` with exponent 3, and that is 6.5.


## 5.7 Precision, range and error

> [!sec]- Read 5.7
> For a fixed total number of bits, there is a trade-off. **Precision** depends on the size of the mantissa, because more mantissa bits store more significant digits. **Range** depends on the size of the exponent, because more exponent bits allow the point to move further. Taking bits from one and giving them to the other improves one and harms the other.
>
> Compared with fixed point using the same number of bits, floating point has a much greater range. Fixed point is simpler and faster to process and its values are evenly spaced. Floating point values are close together near zero and further apart as they grow.
>
> **Underflow** occurs when a number is too close to zero to be represented, so it is stored as zero. Overflow occurs when it is too large. A **rounding error** occurs when a number cannot be represented exactly and the nearest available value is stored.
>
> AQA asks for two measures. The absolute error is the difference between the true value and the stored value. The relative error is the absolute error divided by the true value, often given as a percentage.
>
> > [!example] Storing 4.3 with 3 bits after the binary point
> > Values are $0.125$ apart, and the nearest to 4.3 is $4.25$.
> > Absolute error: $4.3 - 4.25 = 0.05$.
> > Relative error: $0.05 \div 4.3 = 0.0116$, or about $1.2\%$.
>
> ```python
> total = 0.0
> for i in range(10):
>     total += 0.1
> print(total == 1.0, total)            # False 0.9999999999999999
> print(abs(total - 1.0) < 1e-9)        # True
> ```
>
> The lesson for programmers is never to test floats with `==`. Check that they are close enough, and store money as a whole number of pence.

## Key Terms

[[05 Definitions#Bit|bit]], [[05 Definitions#Nibble|nibble]], [[05 Definitions#Hexadecimal|hexadecimal]], [[05 Definitions#Two's complement|two's complement]], [[05 Definitions#Sign and magnitude|sign and magnitude]], [[05 Definitions#Overflow|overflow]], [[05 Definitions#Underflow|underflow]], [[05 Definitions#Fixed point|fixed point]], [[05 Definitions#Floating point|floating point]], [[05 Definitions#Mantissa|mantissa]], [[05 Definitions#Exponent|exponent]], [[05 Definitions#Normalised form|normalised form]], [[05 Definitions#Mask|mask]], [[05 Definitions#Rounding error|rounding error]]

## Summary

Every number in a computer is a fixed-length pattern of bits, and the format chosen decides its range, its precision and what can go wrong.

---
Worked problems are in [[05 Practice Questions]] and the chapter paper is [[05 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 5})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 5, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
