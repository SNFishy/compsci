---
cssclasses: ["oc-wide", "oc-site", "oc-datasheet"]
tags: ["oc/datasheet"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] [[Chapters|Chapters]] [[Trainers|Trainers]] [[Exam Prep|Exams]] **[[Look Up|Look Up]]** [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Look Up", "Look Up"], [null, "Reference Tables"]]})
```

> [!subnav]
> [[Look Up|Overview]] [[Formula Book|Formula Book]] **Tables** [[Spec Checklist|Spec]] [[All Equations|Formulae]] [[All Definitions|Definitions]]

# Reference Tables

> [!lede]
> Numbers and tables you keep needing: powers of two, hex, ASCII, Big-O, gates, ports and the assembly instruction set.

> [!about]- How this page works
> Use these while you practise, but learn the powers of two up to 2 to the 10, the hex digits and the sorting costs: exams expect them from memory.

## Powers of two
| Power | Value | Power | Value |
|---|---|---|---|
| $2^{0}$ | 1 | $2^{16}$ | 65,536 |
| $2^{1}$ | 2 | $2^{17}$ | 131,072 |
| $2^{2}$ | 4 | $2^{18}$ | 262,144 |
| $2^{3}$ | 8 | $2^{19}$ | 524,288 |
| $2^{4}$ | 16 | $2^{20}$ | 1,048,576 |
| $2^{5}$ | 32 | $2^{21}$ | 2,097,152 |
| $2^{6}$ | 64 | $2^{22}$ | 4,194,304 |
| $2^{7}$ | 128 | $2^{23}$ | 8,388,608 |
| $2^{8}$ | 256 | $2^{24}$ | 16,777,216 |
| $2^{9}$ | 512 | $2^{25}$ | 33,554,432 |
| $2^{10}$ | 1,024 | $2^{26}$ | 67,108,864 |
| $2^{11}$ | 2,048 | $2^{27}$ | 134,217,728 |
| $2^{12}$ | 4,096 | $2^{28}$ | 268,435,456 |
| $2^{13}$ | 8,192 | $2^{29}$ | 536,870,912 |
| $2^{14}$ | 16,384 | $2^{30}$ | 1,073,741,824 |
| $2^{15}$ | 32,768 | $2^{31}$ | 2,147,483,648 |
| $2^{16}$ | 65,536 | $2^{32}$ | 4,294,967,296 |

## Binary and hexadecimal
| Denary | Binary | Hex | Denary | Binary | Hex |
|---|---|---|---|---|---|
| 0 | `0000` | `0` | 8 | `1000` | `8` |
| 1 | `0001` | `1` | 9 | `1001` | `9` |
| 2 | `0010` | `2` | 10 | `1010` | `A` |
| 3 | `0011` | `3` | 11 | `1011` | `B` |
| 4 | `0100` | `4` | 12 | `1100` | `C` |
| 5 | `0101` | `5` | 13 | `1101` | `D` |
| 6 | `0110` | `6` | 14 | `1110` | `E` |
| 7 | `0111` | `7` | 15 | `1111` | `F` |

## ASCII
| Characters | Denary | Hex |
|---|---|---|
| space | 32 | `20` |
| `0` to `9` | 48 to 57 | `30` to `39` |
| `A` to `Z` | 65 to 90 | `41` to `5A` |
| `a` to `z` | 97 to 122 | `61` to `7A` |

## Units of storage
| Decimal unit | Bytes | Binary unit | Bytes |
|---|---|---|---|
| 1 kB | 1,000 | 1 KiB | 1,024 |
| 1 MB | 1,000,000 | 1 MiB | 1,048,576 |
| 1 GB | 1,000,000,000 | 1 GiB | 1,073,741,824 |
| 1 TB | 1,000,000,000,000 | 1 TiB | 1,099,511,627,776 |

## Sorting algorithms
| Sort | Best | Average | Worst | Extra space | Stable |
|---|---|---|---|---|---|
| Bubble (with early stop) | $O(n)$ | $O(n^2)$ | $O(n^2)$ | $O(1)$ | Yes |
| Insertion | $O(n)$ | $O(n^2)$ | $O(n^2)$ | $O(1)$ | Yes |
| Selection | $O(n^2)$ | $O(n^2)$ | $O(n^2)$ | $O(1)$ | No (swapping version) |
| Merge | $O(n\log n)$ | $O(n\log n)$ | $O(n\log n)$ | $O(n)$ | Yes |
| Quick | $O(n\log n)$ | $O(n\log n)$ | $O(n^2)$ | $O(\log n)$ on average | No |
| Heap | $O(n\log n)$ | $O(n\log n)$ | $O(n\log n)$ | $O(1)$ | No |

## Data structures
| Structure | Look-up | Insert | Delete | Note |
|---|---|---|---|---|
| Array, by index | $O(1)$ | $O(n)$ | $O(n)$ | Insert and delete shift items |
| Linked list, node known | $O(n)$ to find | $O(1)$ | $O(1)$ | Doubly linked for delete |
| Hash table | $O(1)$ average | $O(1)$ average | $O(1)$ average | $O(n)$ worst case |
| Balanced search tree | $O(\log n)$ | $O(\log n)$ | $O(\log n)$ | Keeps order |
| Binary heap | min in $O(1)$ | $O(\log n)$ | min in $O(\log n)$ | Priority queue |

## Logic gates
| A | B | AND | OR | XOR | NAND | NOR | XNOR |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 |
| 0 | 1 | 0 | 1 | 1 | 1 | 0 | 0 |
| 1 | 0 | 0 | 1 | 1 | 1 | 0 | 0 |
| 1 | 1 | 1 | 1 | 0 | 0 | 0 | 1 |

## Assembly instructions (LMC style)
| Instruction | Code | What it does |
|---|---|---|
| `HLT` | 000 | Stop |
| `ADD x` | 1xx | ACC = ACC + memory[x] |
| `SUB x` | 2xx | ACC = ACC − memory[x] |
| `STA x` | 3xx | memory[x] = ACC |
| `LDA x` | 5xx | ACC = memory[x] |
| `BRA x` | 6xx | Go to x |
| `BRZ x` | 7xx | Go to x if ACC is 0 |
| `BRP x` | 8xx | Go to x if ACC is 0 or more |
| `INP` | 901 | ACC = input |
| `OUT` | 902 | Output ACC |
| `DAT n` | n | Reserve a location holding n |

## Common ports
| Port | Service | Transport |
|---|---|---|
| 20 | FTP data | TCP |
| 21 | FTP control | TCP |
| 22 | SSH, SFTP | TCP |
| 25 | SMTP | TCP |
| 53 | DNS | UDP and TCP |
| 80 | HTTP | TCP |
| 110 | POP3 | TCP |
| 143 | IMAP | TCP |
| 443 | HTTPS | TCP (HTTP/3 uses UDP) |

> [!pagefoot]
> [[Look Up|← Back to Look Up]] [[00 Home|⌂ Home]]
