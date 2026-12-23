---
cssclasses: ["oc-page", "oc-site", "oc-exam", "oc-qpage"]
chapter: 21
page: "questions"
tags: ["oc/ch21", "oc/questions"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 21"]]})
```

> [!tabs]
> [[21 Source Notes|Source]] [[21 Simple Notes|Simple]] [[21 Derivations|Proofs]] [[21 Flashcards|Flashcards]] **Questions** [[21 Exam Paper|Paper]] [[21 Definitions|Defs]] [[21 Equations|Eqns]] [[20 Practice Questions|◀ 20]] [[22 Practice Questions|22 ▶]]

# 21 · Practice Questions

> [!lede]
> 30 questions for chapter 21

> [!about]- How this page works
> 16 written questions (short answers, proofs, explain-why, true or false) and 14 worked questions with full solutions. Type an answer and it is auto-marked against the mark scheme; you can always change the mark.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/qflip", {chapter: 21})
```

> [!list]- Show all 30 questions as one long list (for searching or printing)
> ### Question 21-1
> Explain the difference between a permutation and a combination, with an example of each. [4]
>
> > [!mine]- Mark scheme
> > - in a permutation the order matters ✓
> > - an example such as the order of finishers in a race ✓
> > - in a combination the order does not matter ✓
> > - an example such as choosing members of a team ✓
>
>
> ### Question 21-2
> A drawer holds 10 blue and 10 black socks. State how many must be taken in the dark to be sure of a pair of the same colour, and explain why. [2]
>
> > [!mine]- Mark scheme
> > - 3 socks ✓
> > - there are two colours (boxes), so three socks must include two of one colour ✓
>
>
> ### Question 21-3
> Explain how to find the expected number of fixed points in a random permutation of n items (items that stay in their own place). [4]
>
> > [!mine]- Mark scheme
> > - let an indicator variable be 1 if item i stays in place ✓
> > - the probability of this is 1/n ✓
> > - add the expected values using linearity, with no need for independence ✓
> > - the total is n times 1/n, which is 1 ✓
>
>
> ### Question 21-4
> Describe what is meant by the base rate fallacy. [2]
>
> > [!mine]- Mark scheme
> > - ignoring how common the event is before the evidence is seen ✓
> > - so that the probability of a cause given a positive test is judged far too high for rare events ✓
>
>
> ### Question 21-5
> Why do you divide by k! to get combinations from permutations? [2]
>
> > [!mine]- Model answer
> > Each selection of k items appears once for every order of those items, and there are k! orders. Dividing counts each selection once.
>
>
> ### Question 21-6
> Why can a very accurate detector of a rare attack give mostly false alarms? [2]
>
> > [!mine]- Model answer
> > Safe events are far more common than attacks. A small error rate on a huge number of safe events gives more alarms than the few real attacks do.
>
>
> ### Question 21-7
> Why is linearity of expectation so useful for analysing algorithms? [2]
>
> > [!mine]- Model answer
> > A complicated count can be split into simple indicator variables. Their expected values can be added even when they affect one another.
>
>
> ### Question 21-8
> Why does a 128-bit hash give only about 64 bits of security against collisions? [2]
>
> > [!mine]- Model answer
> > Collisions can be between any two inputs, and the number of pairs grows with the square of the number of inputs. A match is expected after about 2 to the 64 inputs.
>
>
> ### Question 21-9
> Why are two disjoint events with positive probability not independent? [2]
>
> > [!mine]- Model answer
> > If one happens the other cannot, so knowing about one changes the probability of the other to zero.
>
>
> ### Question 21-10
> True or false? The number of subsets of size 3 of a 10-element set equals the number of subsets of size 7. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** Choosing 3 to include is the same as choosing 7 to leave out.
>
>
> ### Question 21-11
> True or false? If two events cannot happen together, they are independent. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** If both have positive probability, one happening rules out the other, so they are dependent.
>
>
> ### Question 21-12
> True or false? Pr(A given B) is always equal to Pr(B given A). Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** They are equal only in special cases, such as when A and B have equal probabilities.
>
>
> ### Question 21-13
> True or false? Two people in a group of 23 are certain to share a birthday. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It is only a little more likely than not. 367 people are needed to be certain.
>
>
> ### Question 21-14
> True or false? The expected value of a fair six-sided die is 3.5. Give a reason. [2]
>
> > [!mine]- Answer
> > **True.** $(1+2+3+4+5+6)/6 = 3.5$, although 3.5 can never be thrown.
>
>
> ### Question 21-15
> True or false? The union bound needs the events to be independent. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It holds for any events.
>
>
> ### Question 21-16
> True or false? The variance of a random variable can be negative. Give a reason. [2]
>
> > [!mine]- Answer
> > **False.** It is an average of squares.
>
>
> ### Question 21-17
> 5 different jobs are given to 5 different people chosen from 10. How many ways are there to do this? [2]
>
> > [!mine]- Worked answer
> > Order matters and there are no repeats, so multiply the choices for each position.
> > 10 × 9 × 8 × 7 × 6 = 30240.
> > **Answer: $30{,}240$**
>
>
> ### Question 21-18
> In how many different ways can the letters of TABLES be arranged? [3]
>
> > [!mine]- Worked answer
> > There are 6 letters, so $6! = 720$ orders if all were different.
> > No letter is repeated.
> > The number is 720.
> > **Answer: $720$**
>
>
> ### Question 21-19
> Passwords of length 3 are made from lower-case letters (26 symbols) and digits (10 symbols). Repeats are allowed. How many passwords contain at least one of digits? [3]
>
> > [!mine]- Worked answer
> > All passwords: $36^3 = 46656$.
> > Passwords with none of digits: $26^3 = 17576$.
> > Subtract: 46656 - 17576 = 29080.
> > **Answer: $29{,}080$**
>
>
> ### Question 21-20
> How many integers from 1 to 185 are divisible by 7 or by 4 (or both)? [3]
>
> > [!mine]- Worked answer
> > Multiples of 7: 26.
> > Multiples of 4: 46.
> > Multiples of both are multiples of 28: 6.
> > 26 + 46 - 6 = 66.
> > **Answer: $66$**
>
>
> ### Question 21-21
> 639 keys are stored in a hash table with 10 slots that uses chaining. What is the largest number k for which you can be certain that some slot holds at least k keys? [2]
>
> > [!mine]- Worked answer
> > 639 ÷ 10 = 63.900.
> > Some slot must hold at least the average, rounded up: 64.
> > **Answer: $64$**
>
>
> ### Question 21-22
> 4% of files are infected. A check flags 80% of those that are infected and 10% of those that are not. One of the files is flagged. What is the probability that it is infected? Give a decimal to 3 significant figures. [4]
>
> > [!mine]- Worked answer
> > Flagged and infected: 0.04 × 0.8 = 0.032.
> > Flagged and not infected: 0.96 × 0.1 = 0.096.
> > Flagged in total: 0.128.
> > 0.032 ÷ 0.128 = 0.25.
> > **Answer: $0.25$**
>
>
> ### Question 21-23
> 66 packets are sent, and each is lost with probability 0.4, independently. What is the expected number of lost packets? [1]
>
> > [!mine]- Worked answer
> > Use an indicator for each packet and add the expected values.
> > 66 × 0.4 = 26.4.
> > **Answer: $26.4$**
>
>
> ### Question 21-24
> 20 keys are hashed independently and uniformly into 100 slots. What is the probability that at least two keys share a slot? Give 3 significant figures (work it out exactly, not with the approximation). [3]
>
> > [!mine]- Worked answer
> > Find the probability of no collision: $100/100 \times 99/100 \times \dots$ with 20 factors, the last being 81/100.
> > No collision: 0.13040.
> > At least one collision: 1 - 0.13040 = 0.8696.
> > **Answer: $0.8696$**
>
>
> ### Question 21-25
> Each of 6 servers is busy with probability 0.5, independently. What is the probability that exactly 2 of them are busy? Give 3 significant figures. [3]
>
> > [!mine]- Worked answer
> > Choose which are busy: $\binom{6}{2} = 15$.
> > Each choice has probability $0.5^2 \times 0.5^{4}$.
> > The probability is 0.2344.
> > **Answer: $0.2344$**
>
>
> ### Question 21-26
> A team of 3 is chosen from 6 people. The order does not matter. How many teams are possible? [2]
>
> > [!mine]- Worked answer
> > This is a combination: $\binom{6}{3}$.
> > $6! / (3! \times 3!) = 20$.
> > **Answer: $20$**
>
>
> ### Question 21-27
> In how many different ways can the letters of LEVEL be arranged? [3]
>
> > [!mine]- Worked answer
> > There are 5 letters, so $5! = 120$ orders if all were different.
> > Repeated letters: E appears 2 times, L appears 2 times. Divide by 2! × 2! = 4.
> > The number is 30.
> > **Answer: $30$**
>
>
> ### Question 21-28
> Passwords of length 3 are made from the digits 0 to 4 (5 symbols) and the letters x, y, z (3 symbols). Repeats are allowed. How many passwords contain at least one of the letters x, y, z? [3]
>
> > [!mine]- Worked answer
> > All passwords: $8^3 = 512$.
> > Passwords with none of the letters x, y, z: $5^3 = 125$.
> > Subtract: 512 - 125 = 387.
> > **Answer: $387$**
>
>
> ### Question 21-29
> How many integers from 1 to 778 are divisible by 9 or by 10 (or both)? [3]
>
> > [!mine]- Worked answer
> > Multiples of 9: 86.
> > Multiples of 10: 77.
> > Multiples of both are multiples of 90: 8.
> > 86 + 77 - 8 = 155.
> > **Answer: $155$**
>
>
> ### Question 21-30
> Items are placed in 12 boxes. What is the smallest number of items that guarantees that some box holds at least 4, however they are placed? [2]
>
> > [!mine]- Worked answer
> > With 3 items in every box there are 12 × 3 = 36 items and no box holds 4.
> > One more item forces it: 37.
> > **Answer: $37$**
>
>

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
