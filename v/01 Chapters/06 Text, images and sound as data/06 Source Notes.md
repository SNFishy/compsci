---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 6
page: "source"
tags: ["oc/ch06", "oc/source"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 6"]]})
```

> [!tabs]
> **Source** [[06 Simple Notes|Simple]] [[06 Derivations|Proofs]] [[06 Flashcards|Flashcards]] [[06 Practice Questions|Questions]] [[06 Exam Paper|Paper]] [[06 Definitions|Defs]] [[06 Equations|Eqns]] [[05 Source Notes|◀ 5]] [[07 Source Notes|7 ▶]]

# 6 · Text, images and sound as data

> [!lede]
> The full notes for chapter 6, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 6 · Source Notes
> Written for this site from the AQA and OCR A-level Computer Science specifications; read alongside Isaac Computer Science, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 6, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 6})
```

## Contents
[[#6.1 Units and how bits get meaning|6.1]] · [[#6.2 Characters|6.2]] · [[#6.3 Detecting errors|6.3]] · [[#6.4 Bitmap images|6.4]] · [[#6.5 Vector graphics|6.5]] · [[#6.6 Digital sound|6.6]] · [[#6.7 MIDI|6.7]]

## 6.1 Units and how bits get meaning

> [!sec]- Read 6.1
> The byte `01000001` might be the number 65, the letter A or a dark shade of grey. Bits have no meaning of their own; the program that reads them decides how they are interpreted. A **file format** is an agreed layout that tells a program how to interpret the bits in a file.
>
> Sizes use two families of prefixes, and AQA expects you to know both:
>
> | Decimal | Bytes | Binary | Bytes |
> |---|---|---|---|
> | kilobyte (kB) | $10^3$ | kibibyte (KiB) | $2^{10} = 1024$ |
> | megabyte (MB) | $10^6$ | mebibyte (MiB) | $2^{20}$ |
> | gigabyte (GB) | $10^9$ | gibibyte (GiB) | $2^{30}$ |
> | terabyte (TB) | $10^{12}$ | tebibyte (TiB) | $2^{40}$ |
>
> OCR questions sometimes say that 1 kilobyte is 1024 bytes, so read the question. A capital B means bytes and a small b means bits. Network speeds are usually quoted in bits per second, while file sizes are in bytes.
>
> > [!example] Time to send a file
> > A 6 MB file is sent at 8 Mbit/s, using decimal prefixes.
> > Size in bits: $6 \times 10^6 \times 8 = 48 \times 10^6$.
> > Time: $48 \times 10^6 \div (8 \times 10^6) = 6$ s.
>
> **Analogue data** varies continuously, such as the pressure of a sound wave. **Digital data** takes only separate, countable values. A computer can store only digital data, so sound and light must be sampled, which always loses some detail.


## 6.2 Characters

> [!sec]- Read 6.2
> A **character set** is the full list of characters that a computer can represent, each with its own binary code. **ASCII** uses 7 bits for each character, which gives 128 codes for English letters, digits, punctuation and control characters. An 8th bit is often stored too, either as 0 or for extra symbols.
>
> The codes are in a helpful order. `A` is 65, `a` is 97 and `0` is 48, and the rest follow on. A capital and its small letter differ by 32, which is a single bit.
>
> The character `7` is not the number 7. As a character it has code 55, stored as `0110111`, while the pure binary integer 7 is `0000111`. To turn a digit character into its value, subtract 48.
>
> **Unicode** is a character set designed to include the characters of every writing system, along with symbols and emoji. It has room for over a million codes. The first 128 codes match ASCII, so old text files still work.
>
> ```python
> print(ord("A"), ord("a"), chr(66))          # 65 97 B
> print(ord("7") - ord("0"))                  # 7
> for ch in ("A", "é", "€"):
>     print(ch, ord(ch), len(ch.encode("utf-8")))
> # A 65 1
> # é 233 2
> # € 8364 3
> ```
>
> The code of a character and how it is stored are two different things. **UTF-8** is an encoding of Unicode that uses between 1 and 4 bytes for each character. Common English characters take 1 byte, so English text is no larger than in ASCII. UTF-32 uses 4 bytes for every character, which is simple but wasteful.


## 6.3 Detecting errors

> [!sec]- Read 6.3
> Bits can be flipped by electrical interference when they are sent. Several methods add extra, redundant bits so that the receiver can notice.
>
> **Parity checking** adds one bit so that the total number of 1s is even (even parity) or odd (odd parity). The receiver counts the 1s, and a wrong result means that an error has occurred. If two bits are flipped the parity is right again, so the error is missed, and there is no way to tell which bit is wrong.
>
> **Majority voting** sends each bit three times and takes the value that occurs most often. It can correct a single flipped bit in each group of three, but it triples the amount of data sent.
>
> A **checksum** is a value calculated from a block of data and sent with it; the receiver repeats the calculation and compares the results. A **check digit** is a single digit calculated from the other digits of a code and added to the end, as in the last digit of an ISBN or a bar code. It catches most typing mistakes.
>
> > [!example] Even parity
> > The 7 bits `1011001` contain four 1s, which is already even, so the parity bit is 0 and `01011001` is sent.
> > If `01011101` arrives, it has five 1s. That is odd, so an error has been detected.
>
> ```python
> def isbn13_check(first12):
>     total = 0
>     for i, d in enumerate(first12):
>         total += int(d) * (1 if i % 2 == 0 else 3)
>     return (10 - total % 10) % 10
>
> print(isbn13_check("978030640615"))   # 7
> ```


## 6.4 Bitmap images

> [!sec]- Read 6.4
> A **bitmap** image is stored as a grid of pixels, each with a binary code for its colour. A **pixel** is the smallest addressable element of an image. The **resolution** is the number of pixels in the image, given as width × height, or as a density in pixels per inch. The **colour depth** is the number of bits used for each pixel.
>
> With $d$ bits per pixel there are $2^d$ possible colours: 1 bit gives 2, 8 bits give 256, and 24 bits (8 each for red, green and blue) give about 16.8 million.
>
> > [!example] Size of a bitmap
> > An image is $800 \times 600$ pixels with 256 colours.
> > 256 colours need $\log_2 256 = 8$ bits.
> > Size $= 800 \times 600 \times 8 = 3\,840\,000$ bits $= 480\,000$ bytes $= 480$ kB.
>
> This is the size of the pixel data only. The file also holds **metadata**, which is data about the image itself, such as its width, height, colour depth, the date and the camera settings. Without the width, a program could not tell where each row of pixels ends.
>
> Raising the resolution or the colour depth improves the quality and also the file size. Doubling both the width and the height makes the file four times as large, since there are four times as many pixels.
>
> When a bitmap is enlarged, no new detail appears. The existing pixels are simply drawn larger, and the image looks blocky, or pixelated.


## 6.5 Vector graphics

> [!sec]- Read 6.5
> A **vector graphic** stores an image as a list of geometric objects, together with the properties of each object. A circle might be stored as its centre, its radius, a fill colour, a line colour and a line thickness. The computer works out the pixels when it draws the image.
>
> | | Bitmap | Vector |
> |---|---|---|
> | Stores | the colour of every pixel | the properties of shapes |
> | When enlarged | becomes pixelated | stays sharp |
> | File size | depends on resolution and colour depth | depends on the number of objects |
> | Good for | photographs | logos, diagrams, fonts, maps |
> | Editing | single pixels | whole objects |
>
> > [!example] Comparing sizes
> > A plain logo has a red square and a white circle.
> > As a $1000 \times 1000$ bitmap with 24-bit colour it needs $1000 \times 1000 \times 24 \div 8 = 3\,000\,000$ bytes.
> > As a vector it needs two objects, each with a handful of properties, so perhaps 100 bytes.
> > At poster size the vector file is still the same size, and still sharp.
>
> Vector graphics are poor for photographs, because a photograph is not made from simple shapes. A scene would need an enormous number of tiny objects to describe it. Vector images also take processing time to draw, since every object has to be calculated again each time.
>
> The comparison is asked for by AQA in particular. In an answer, link each property to the use in the question: a company logo must appear on both a business card and the side of a lorry, so scaling without loss is the deciding point.


## 6.6 Digital sound

> [!sec]- Read 6.6
> A microphone turns a sound wave into a changing voltage. An **analogue-to-digital converter** (ADC) measures the voltage at regular intervals and stores each measurement as a binary number. To play the sound, a digital-to-analogue converter (DAC) turns the numbers back into a voltage that drives a loudspeaker.
>
> The **sample rate** is the number of samples taken each second, measured in hertz. The **sample resolution** (or bit depth) is the number of bits used to store each sample. CD quality uses 44,100 Hz, 16 bits and 2 channels.
>
> > [!example] Size of one minute of CD-quality stereo
> > $44\,100 \times 16 \times 60 \times 2 = 84\,672\,000$ bits.
> > Divide by 8: $10\,584\,000$ bytes, which is about 10.6 MB.
>
> **Nyquist's theorem** says that the sample rate must be at least twice the highest frequency in the sound to be able to recreate it accurately. People hear up to about 20,000 Hz, so a rate just above 40,000 Hz is needed, which explains the CD figure.
>
> Rounding each measurement to the nearest available level causes quantisation error. More bits per sample give more levels, so the error is smaller and quiet detail is kept.
>
> ```python
> def sound_bytes(rate, bits, seconds, channels=1):
>     return rate * bits * seconds * channels // 8
>
> print(sound_bytes(44100, 16, 60, 2))   # 10584000
> print(sound_bytes(8000, 8, 60))        # 480000
> ```


## 6.7 MIDI

> [!sec]- Read 6.7
> **MIDI** (Musical Instrument Digital Interface) stores music as a list of instructions and not as a recording of the sound. Each **event message** describes an action, such as a note being pressed or released, and includes data such as the channel (which instrument), the pitch and the velocity (how hard the key was struck). MIDI is on the AQA specification only.
>
> A synthesiser reads the messages and creates the sound, so the same file can sound different on different equipment.
>
> The advantages of MIDI over sampled sound are:
> - the files are much smaller, as only the events are stored
> - single notes can be edited, and the instrument, key or speed can be changed easily
> - no background noise is recorded, and there is no loss of quality when it is edited
>
> The disadvantages are that it cannot store a voice or other natural sounds, and that the result depends on the quality of the synthesiser.
>
> > [!example] MIDI against samples
> > A tune has 200 notes. Each needs a note-on and a note-off message of 3 bytes.
> > MIDI: $200 \times 2 \times 3 = 1200$ bytes, plus timing data.
> > One minute of 16-bit mono sound at 44,100 Hz: $44\,100 \times 2 \times 60 = 5\,292\,000$ bytes.
> > The recording is thousands of times larger.
>
> There is a neat comparison to remember: MIDI is to sampled sound what vector graphics are to bitmaps. In each pair, one stores instructions for making the result and the other stores measurements of it.

## Key Terms

[[06 Definitions#ASCII|ASCII]], [[06 Definitions#Unicode|unicode]], [[06 Definitions#Parity bit|parity bit]], [[06 Definitions#Majority voting|majority voting]], [[06 Definitions#Checksum|checksum]], [[06 Definitions#Check digit|check digit]], [[06 Definitions#Pixel|pixel]], [[06 Definitions#Resolution|resolution]], [[06 Definitions#Colour depth|colour depth]], [[06 Definitions#Metadata|metadata]], [[06 Definitions#Vector graphic|vector graphic]], [[06 Definitions#Sample rate|sample rate]], [[06 Definitions#Sample resolution|sample resolution]], [[06 Definitions#MIDI|MIDI]]

## Summary

Text, pictures and sound all become numbers by agreeing codes or by sampling, and the number of bits used decides both the quality and the file size.

---
Worked problems are in [[06 Practice Questions]] and the chapter paper is [[06 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 6})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 6, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
