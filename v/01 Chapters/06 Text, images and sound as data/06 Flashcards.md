---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 6
page: "flashcards"
tags: ["oc/ch06", "oc/flashcards"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 6"]]})
```

> [!tabs]
> [[06 Source Notes|Source]] [[06 Simple Notes|Simple]] [[06 Derivations|Proofs]] **Flashcards** [[06 Practice Questions|Questions]] [[06 Exam Paper|Paper]] [[06 Definitions|Defs]] [[06 Equations|Eqns]] [[05 Flashcards|◀ 5]] [[07 Flashcards|7 ▶]]

# 6 · Flashcards

> [!lede]
> 84 flashcards for chapter 6. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch06/definitions
Define: ASCII::A character set that uses 7 bits per character, giving 128 codes.
Define: Unicode::A character set designed to include the characters of every writing system.
Define: Parity bit::An extra bit added so that the total number of 1s is even, or odd, as agreed.
Define: Majority voting::Sending each bit three times and accepting the value received most often.
Define: Checksum::A value calculated from a block of data and sent with it so that the receiver can check for errors.
Define: Check digit::A digit calculated from the other digits of a code and added to it to catch input errors.
Define: Pixel::The smallest addressable element of an image.
Define: Resolution::The number of pixels in an image, or the number of pixels per unit length.
Define: Colour depth::The number of bits used to store the colour of each pixel.
Define: Metadata::Data about a file, such as the width, height and colour depth of an image.
Define: Vector graphic::An image stored as a list of geometric objects and their properties.
Define: Sample rate::The number of sound samples taken per second, measured in hertz.
Define: Sample resolution::The number of bits used to store each sound sample.
Define: MIDI::A format that stores music as event messages that tell a device which notes to play.

## Name the term
#flashcards/oc/ch06/terms
Which term means: A character set that uses 7 bits per character, giving 128 codes.::ASCII
Which term means: A character set designed to include the characters of every writing system.::Unicode
Which term means: An extra bit added so that the total number of 1s is even, or odd, as agreed.::Parity bit
Which term means: Sending each bit three times and accepting the value received most often.::Majority voting
Which term means: A value calculated from a block of data and sent with it so that the receiver can check for errors.::Checksum
Which term means: A digit calculated from the other digits of a code and added to it to catch input errors.::Check digit
Which term means: The smallest addressable element of an image.::Pixel
Which term means: The number of pixels in an image, or the number of pixels per unit length.::Resolution
Which term means: The number of bits used to store the colour of each pixel.::Colour depth
Which term means: Data about a file, such as the width, height and colour depth of an image.::Metadata
Which term means: An image stored as a list of geometric objects and their properties.::Vector graphic
Which term means: The number of sound samples taken per second, measured in hertz.::Sample rate
Which term means: The number of bits used to store each sound sample.::Sample resolution
Which term means: A format that stores music as event messages that tell a device which notes to play.::MIDI

## Equations
#flashcards/oc/ch06/equations
State the formula for: Size of a bitmap::$S = w \times h \times d$
In $S = w \times h \times d$, what does each symbol mean?::$S$ = size in bits, $w$ = width in pixels, $h$ = height in pixels, $d$ = colour depth in bits
When do you use: Size of a bitmap?::Use for the smallest possible file size before metadata and compression. Divide by 8 for bytes.
State the formula for: Number of colours::$C = 2^{d}$
In $C = 2^{d}$, what does each symbol mean?::$C$ = number of colours available, $d$ = colour depth in bits
When do you use: Number of colours?::Use in reverse, $d = \lceil \log_2 C \rceil$, to find the bits needed for a given number of colours.
State the formula for: Size of a sound recording::$S = f \times b \times t \times c$
In $S = f \times b \times t \times c$, what does each symbol mean?::$S$ = size in bits, $f$ = sample rate in Hz, $b$ = sample resolution in bits, $t$ = time in seconds, $c$ = number of channels
When do you use: Size of a sound recording?::Use for uncompressed sound. Stereo has 2 channels.
State the formula for: Nyquist's theorem::$f_s \geq 2 f_{\max}$
In $f_s \geq 2 f_{\max}$, what does each symbol mean?::$f_s$ = sample rate, $f_{\max}$ = highest frequency in the sound
When do you use: Nyquist's theorem?::Use to choose a sample rate that keeps all the frequencies wanted.

## Key facts
#flashcards/oc/ch06/facts
How many characters can 7-bit ASCII represent?::128.
What is the ASCII code for `C` if `A` is 65?::67.
What is the main advantage of Unicode over ASCII?::It can represent the characters of all languages, not just English.
How many bits per pixel are needed for 16 colours?::4, because $2^4 = 16$.
What is metadata in an image file?::Data about the image, such as its width, height and colour depth.
What happens to a bitmap when it is enlarged?::It becomes pixelated, because no new detail is added.
What does an ADC do?::It measures an analogue signal at regular intervals and gives digital values.
What does Nyquist's theorem say?::The sample rate must be at least twice the highest frequency in the sound.
What does a MIDI file contain?::Event messages such as note on and note off, with pitch and velocity.
How many bytes are in a kibibyte?::1024.
Which error will a single parity bit miss?::Any even number of flipped bits, such as two.

## Explain why
#flashcards/oc/ch06/why
Why does a logo usually suit a vector format?::It is made of simple shapes, the file is small, and it can be scaled to any size without losing quality.
Why is CD sound sampled at 44,100 Hz?::People can hear up to about 20,000 Hz, and the sample rate must be at least twice the highest frequency.
Why must a bitmap file contain metadata?::The program needs the width, height and colour depth to turn the stream of bits back into rows of coloured pixels.
Why can a parity bit not be used to correct an error?::It shows only that an odd number of bits has changed, not which one.
Why does raising the sample resolution improve quality?::There are more levels available, so each stored value is closer to the true amplitude.

## True or false
#flashcards/oc/ch06/truefalse
True or false: Unicode uses the same codes as ASCII for its first 128 characters.::True. This keeps older ASCII text readable.
True or false: A colour depth of 8 bits gives 8 colours.::False. It gives $2^8 = 256$ colours.
True or false: Increasing the sample rate makes the file larger.::True. More samples are stored for each second.
True or false: MIDI files can store a recording of someone speaking.::False. MIDI stores note events only. Speech has to be sampled.
True or false: Majority voting can correct a single flipped bit in a group of three.::True. The other two copies outvote the wrong one.
True or false: Enlarging a vector graphic makes its file much larger.::False. Only the numbers describing the size change, so the file stays about the same.
True or false: One kilobyte in the decimal system is 1000 bytes.::True. The kibibyte is the unit of 1024 bytes.

## Quick questions
#flashcards/oc/ch06/mcq
An image is $200 \times 100$ pixels with 16 colours. What is the size of the pixel data?::10,000 bytes ($200 \times 100 \times 4 = 80\,000$ bits, which is $10\,000$ bytes.)
Which byte has correct even parity?::10110100 (10110100 has four 1s. The others have three, five and one.)
A sound contains frequencies up to 6,000 Hz. What is the lowest suitable sample rate?::12,000 Hz (By Nyquist, the rate must be at least twice the highest frequency.)
The width and height of a bitmap are both tripled. What happens to the size of the pixel data?::It becomes 9 times as large (The number of pixels is multiplied by $3 \times 3 = 9$.)
Which of these is stored in a vector file?::The radius of a circle (Vector files store the properties of objects.)
What is the ASCII code of the character `5`, if `0` is 48?::53 (The digits follow in order, so `5` is $48 + 5 = 53$.)
How does UTF-8 store characters?::With 1 to 4 bytes, depending on the character (Common characters take 1 byte and rarer ones take more.)
Which change does NOT alter the size of an uncompressed sound recording?::Raising the pitch of the instrument played (Size depends on rate, resolution, time and channels only.)

## Cause and effect
#flashcards/oc/ch06/cause
What does this lead to: The colour depth goes up by 1 bit?::The number of available colours doubles.
What does this lead to: The sample rate is less than twice the highest frequency?::The original sound cannot be recreated accurately.
What does this lead to: Two bits in a byte are flipped?::The parity check does not notice the error.
What does this lead to: A bitmap is enlarged well past its original size?::The pixels become visible and the image looks blocky.
What does this lead to: Text contains characters from several alphabets?::ASCII is not enough and Unicode is needed.
What does this lead to: The sample resolution is reduced?::The quantisation error is larger, but the file is smaller.

## Common mistakes
#flashcards/oc/ch06/mistakes
What is wrong with: "A 256-colour image uses 256 bits per pixel."::It uses 8 bits per pixel, because $2^8 = 256$.
What is wrong with: "Sample rate is the number of bits in each sample."::That is the sample resolution. Sample rate is the number of samples per second.
What is wrong with: "Vectors are always better than bitmaps."::Vectors cannot sensibly describe photographs, so the choice depends on the image.
What is wrong with: "The character 9 is stored as 1001."::As a character it is stored by its code, 57, which is 0111001 in ASCII.
What is wrong with: "A MIDI file is a compressed recording."::It contains no recorded sound at all, only instructions for playing notes.

## Sequences
#flashcards/oc/ch06/order
Put in order: Recording and playing digital sound::Sound waves reach the microphone → The microphone gives a changing voltage → The ADC samples the voltage at regular intervals → Each sample is stored as a binary number → The DAC turns the numbers back into a voltage → The loudspeaker produces the sound
Put in order: Sending a byte using even parity::The sender counts the 1s in the 7 data bits → The parity bit is set to make the total even → The byte is transmitted → The receiver counts the 1s in the byte → If the total is odd, the receiver asks for the byte to be sent again

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
