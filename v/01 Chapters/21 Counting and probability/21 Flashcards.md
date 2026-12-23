---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 21
page: "flashcards"
tags: ["oc/ch21", "oc/flashcards"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 21"]]})
```

> [!tabs]
> [[21 Source Notes|Source]] [[21 Simple Notes|Simple]] [[21 Derivations|Proofs]] **Flashcards** [[21 Practice Questions|Questions]] [[21 Exam Paper|Paper]] [[21 Definitions|Defs]] [[21 Equations|Eqns]] [[20 Flashcards|◀ 20]] [[22 Flashcards|22 ▶]]

# 21 · Flashcards

> [!lede]
> 87 flashcards for chapter 21. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch21/definitions
Define: Product rule::If one stage has a options and the next always has b, together they have a times b results.
Define: Permutation::An arrangement of items in which order matters.
Define: Combination::A selection of items in which order does not matter.
Define: Pigeonhole principle::If more than n items are placed in n boxes, at least one box holds two or more.
Define: Sample space::The set of all possible outcomes of a random experiment.
Define: Event::A set of outcomes, which has a probability.
Define: Conditional probability::The probability of one event given that another event has happened.
Define: Independent events::Events for which the probability of both equals the product of their probabilities.
Define: Bayes' theorem::A rule that finds the probability of A given B from the probability of B given A.
Define: Random variable::A quantity whose value depends on the outcome of a random experiment.
Define: Expected value::The average of a random variable, with each value weighted by its probability.
Define: Indicator variable::A random variable that is 1 if an event happens and 0 if it does not.
Define: Variance::The expected squared distance of a random variable from its expected value.
Define: Union bound::The fact that the probability that at least one event happens is at most the sum of their probabilities.

## Name the term
#flashcards/oc/ch21/terms
Which term means: If one stage has a options and the next always has b, together they have a times b results.::Product rule
Which term means: An arrangement of items in which order matters.::Permutation
Which term means: A selection of items in which order does not matter.::Combination
Which term means: If more than n items are placed in n boxes, at least one box holds two or more.::Pigeonhole principle
Which term means: The set of all possible outcomes of a random experiment.::Sample space
Which term means: A set of outcomes, which has a probability.::Event
Which term means: The probability of one event given that another event has happened.::Conditional probability
Which term means: Events for which the probability of both equals the product of their probabilities.::Independent events
Which term means: A rule that finds the probability of A given B from the probability of B given A.::Bayes' theorem
Which term means: A quantity whose value depends on the outcome of a random experiment.::Random variable
Which term means: The average of a random variable, with each value weighted by its probability.::Expected value
Which term means: A random variable that is 1 if an event happens and 0 if it does not.::Indicator variable
Which term means: The expected squared distance of a random variable from its expected value.::Variance
Which term means: The fact that the probability that at least one event happens is at most the sum of their probabilities.::Union bound

## Equations
#flashcards/oc/ch21/equations
State the formula for: Permutations and combinations::$P(n,k) = \frac{n!}{(n-k)!}, \qquad \binom{n}{k} = \frac{n!}{k!\,(n-k)!}$
In $P(n,k) = \frac{n!}{(n-k)!}, \qquad \binom{n}{k} = \frac{n!}{k!\,(n-k)!}$, what does each symbol mean?::$n$ = number of items to choose from, $k$ = number chosen
When do you use: Permutations and combinations?::Use when no item can be chosen twice: P if order matters, the binomial coefficient if not.
State the formula for: Bayes' theorem::$\Pr(A \mid B) = \frac{\Pr(B \mid A)\Pr(A)}{\Pr(B \mid A)\Pr(A) + \Pr(B \mid \overline{A})\Pr(\overline{A})}$
In $\Pr(A \mid B) = \frac{\Pr(B \mid A)\Pr(A)}{\Pr(B \mid A)\Pr(A) + \Pr(B \mid \overline{A})\Pr(\overline{A})}$, what does each symbol mean?::$A$ = the event of interest, $B$ = the evidence, $\overline{A}$ = the event that A does not happen
When do you use: Bayes' theorem?::Use when finding how likely a cause is after seeing its effect.
State the formula for: Linearity of expectation::$E[X_1 + \dots + X_n] = E[X_1] + \dots + E[X_n]$
In $E[X_1 + \dots + X_n] = E[X_1] + \dots + E[X_n]$, what does each symbol mean?::$X_i$ = any random variables, independent or not
When do you use: Linearity of expectation?::Use when a count can be split into indicator variables.
State the formula for: Birthday approximation::$\Pr(\text{collision}) \approx 1 - e^{-k(k-1)/(2m)}$
In $\Pr(\text{collision}) \approx 1 - e^{-k(k-1)/(2m)}$, what does each symbol mean?::$k$ = number of random items, $m$ = number of equally likely values
When do you use: Birthday approximation?::Use when estimating collisions among hashes or random identifiers.
State the formula for: Binomial probability::$\Pr(X = k) = \binom{n}{k} p^k (1-p)^{n-k}$
In $\Pr(X = k) = \binom{n}{k} p^k (1-p)^{n-k}$, what does each symbol mean?::$X$ = number of successes, $n$ = number of independent trials, $p$ = chance of success in each trial
When do you use: Binomial probability?::Use when counting successes in a fixed number of independent trials.

## Key facts
#flashcards/oc/ch21/facts
How many bit strings of length n contain exactly k ones?::$\binom{n}{k}$
How do you count results with at least one of something?::Count all results and subtract those with none.
What does the pigeonhole principle say about m items in n boxes?::Some box holds at least $\lceil m/n \rceil$ items.
When are two events independent?::When the probability of both equals the product of their probabilities.
Does linearity of expectation need independence?::No.
What is the expected value of an indicator variable?::The probability of its event.
What is the expected number of independent trials until the first success, with chance p each?::$1/p$
How many people make a shared birthday more likely than not?::23
What does Markov's inequality need to be true about X?::X is never negative.
What is the sum of the binomial coefficients in row n?::$2^n$
What does the union bound give?::An upper limit on the chance that at least one of several events happens.

## Explain why
#flashcards/oc/ch21/why
Why do you divide by k! to get combinations from permutations?::Each selection of k items appears once for every order of those items, and there are k! orders. Dividing counts each selection once.
Why can a very accurate detector of a rare attack give mostly false alarms?::Safe events are far more common than attacks. A small error rate on a huge number of safe events gives more alarms than the few real attacks do.
Why is linearity of expectation so useful for analysing algorithms?::A complicated count can be split into simple indicator variables. Their expected values can be added even when they affect one another.
Why does a 128-bit hash give only about 64 bits of security against collisions?::Collisions can be between any two inputs, and the number of pairs grows with the square of the number of inputs. A match is expected after about 2 to the 64 inputs.
Why are two disjoint events with positive probability not independent?::If one happens the other cannot, so knowing about one changes the probability of the other to zero.

## True or false
#flashcards/oc/ch21/truefalse
True or false: The number of subsets of size 3 of a 10-element set equals the number of subsets of size 7.::True. Choosing 3 to include is the same as choosing 7 to leave out.
True or false: If two events cannot happen together, they are independent.::False. If both have positive probability, one happening rules out the other, so they are dependent.
True or false: Pr(A given B) is always equal to Pr(B given A).::False. They are equal only in special cases, such as when A and B have equal probabilities.
True or false: Two people in a group of 23 are certain to share a birthday.::False. It is only a little more likely than not. 367 people are needed to be certain.
True or false: The expected value of a fair six-sided die is 3.5.::True. $(1+2+3+4+5+6)/6 = 3.5$, although 3.5 can never be thrown.
True or false: The union bound needs the events to be independent.::False. It holds for any events.
True or false: The variance of a random variable can be negative.::False. It is an average of squares.

## Quick questions
#flashcards/oc/ch21/mcq
How many ways are there to choose a team of 3 from 8 people?::56 ($\binom{8}{3} = 8 \times 7 \times 6 / 6 = 56$.)
How many bit strings of length 6 start with 1 or end with 0 (or both)?::48 ($32 + 32 - 16 = 48$ by inclusion-exclusion.)
A table has 12 slots and 50 keys are stored. What is certain?::Some slot holds at least 5 keys ($\lceil 50/12 \rceil = 5$.)
A fair coin is thrown 3 times. What is the probability of exactly 2 heads?::3/8 ($\binom{3}{2}/2^3 = 3/8$.)
Pr(A) = 0.5, Pr(B) = 0.4 and Pr(A and B) = 0.2. Which is true?::A and B are independent ($0.5 \times 0.4 = 0.2$. The conditional probability is 0.5 and the union has probability 0.7.)
A request succeeds with probability 0.2, independently each time. What is the expected number of tries up to and including the first success?::5 ($1/p = 1/0.2$.)
Which statement about E[X + Y] is correct?::It equals E[X] + E[Y] for any X and Y (Linearity needs no independence.)
A program's average running time is 3 seconds. What does Markov's inequality say about runs of 30 seconds or more?::They are at most 10% of runs ($\Pr(X \ge 30) \le 3/30$. It is an upper bound.)

## Cause and effect
#flashcards/oc/ch21/cause
What does this lead to: Items are chosen without regard to order?::Divide the number of ordered choices by k!
What does this lead to: More keys than slots are stored in a hash table?::At least two keys share a slot
What does this lead to: A detected event is very rare?::Even an accurate test gives many false alarms
What does this lead to: The number of random identifiers doubles?::The number of pairs that could collide roughly quadruples
What does this lead to: A randomised test with error at most 1/2 is run t times independently?::The error falls to at most $2^{-t}$
What does this lead to: Two sets overlap?::Adding their sizes counts the shared items twice

## Common mistakes
#flashcards/oc/ch21/mistakes
What is wrong with: "The chance of at least one six in 4 throws is 4/6."::Subtract the chance of none: $1 - (5/6)^4 \approx 0.518$. Adding counts overlaps twice.
What is wrong with: "Choosing 3 people from 10 can be done in 10 × 9 × 8 ways."::That counts orders. Divide by 3! to get 120.
What is wrong with: "A test that is 99% accurate means that a positive result is 99% certain to be right."::It depends on how common the condition is. Use Bayes' theorem.
What is wrong with: "After five heads in a row, a fair coin is more likely to show tails."::Independent throws have no memory, so the chance is still 1/2.
What is wrong with: "E[XY] always equals E[X] E[Y]."::This is guaranteed for independent variables, but not in general.

## Sequences
#flashcards/oc/ch21/order
Put in order: Solving a counting problem::Say clearly what one result looks like → Decide whether order matters and whether repeats are allowed → Break the choice into stages or separate cases → Multiply the stages and add the cases → Correct for anything counted more than once → Check the method on a small case by listing it
Put in order: Using Bayes' theorem::Name the cause A and the evidence B → Write down Pr(A) and Pr(not A) → Write down Pr(B given A) and Pr(B given not A) → Find Pr(B) by adding over both cases → Divide Pr(B given A) times Pr(A) by Pr(B)

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
