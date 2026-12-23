---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 4
page: "flashcards"
tags: ["oc/ch04", "oc/flashcards"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 4"]]})
```

> [!tabs]
> [[04 Source Notes|Source]] [[04 Simple Notes|Simple]] [[04 Derivations|Proofs]] **Flashcards** [[04 Practice Questions|Questions]] [[04 Exam Paper|Paper]] [[04 Definitions|Defs]] [[04 Equations|Eqns]] [[03 Flashcards|◀ 3]] [[05 Flashcards|5 ▶]]

# 4 · Flashcards

> [!lede]
> 81 flashcards for chapter 4. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch04/definitions
Define: Abstraction::Removing unnecessary detail from a problem so that the important features stand out.
Define: Decomposition::Breaking a problem down into smaller parts that can be solved separately.
Define: Waterfall model::A methodology in which each stage is completed and signed off before the next one starts.
Define: Agile method::A methodology that delivers working software in short iterations with frequent user feedback.
Define: Spiral model::A methodology that repeats a cycle of planning, risk analysis, development and evaluation.
Define: Syntax error::A mistake that breaks the grammar rules of a language, so the program cannot be translated.
Define: Runtime error::An error that occurs while a program is running and stops it, such as division by zero.
Define: Logic error::A mistake that lets the program run but makes it give the wrong result.
Define: Boundary data::Test data at or just either side of the limits of the values allowed.
Define: Erroneous data::Test data that the program should reject.
Define: Black-box testing::Testing that compares outputs with the specification without looking at the code.
Define: White-box testing::Testing based on the structure of the code, aiming to exercise every path.
Define: Beta testing::Testing of a nearly finished product by a limited group of real users outside the company.
Define: Trace table::A table that records how the variables change as an algorithm is worked through by hand.

## Name the term
#flashcards/oc/ch04/terms
Which term means: Removing unnecessary detail from a problem so that the important features stand out.::Abstraction
Which term means: Breaking a problem down into smaller parts that can be solved separately.::Decomposition
Which term means: A methodology in which each stage is completed and signed off before the next one starts.::Waterfall model
Which term means: A methodology that delivers working software in short iterations with frequent user feedback.::Agile method
Which term means: A methodology that repeats a cycle of planning, risk analysis, development and evaluation.::Spiral model
Which term means: A mistake that breaks the grammar rules of a language, so the program cannot be translated.::Syntax error
Which term means: An error that occurs while a program is running and stops it, such as division by zero.::Runtime error
Which term means: A mistake that lets the program run but makes it give the wrong result.::Logic error
Which term means: Test data at or just either side of the limits of the values allowed.::Boundary data
Which term means: Test data that the program should reject.::Erroneous data
Which term means: Testing that compares outputs with the specification without looking at the code.::Black-box testing
Which term means: Testing based on the structure of the code, aiming to exercise every path.::White-box testing
Which term means: Testing of a nearly finished product by a limited group of real users outside the company.::Beta testing
Which term means: A table that records how the variables change as an algorithm is worked through by hand.::Trace table

## Equations
#flashcards/oc/ch04/equations
State the formula for: Paths through independent decisions::$P = 2^{n}$
In $P = 2^{n}$, what does each symbol mean?::$P$ = number of different paths, $n$ = number of yes/no decisions one after another
When do you use: Paths through independent decisions?::Use to show why testing every path is not practical.
State the formula for: Boundary tests for one range::$T = \{\, a-1,\ a,\ b,\ b+1 \,\}$
In $T = \{\, a-1,\ a,\ b,\ b+1 \,\}$, what does each symbol mean?::$T$ = set of boundary test values, $a$ = smallest whole number allowed, $b$ = largest whole number allowed
When do you use: Boundary tests for one range?::Use when a program accepts whole numbers from $a$ to $b$ inclusive.
State the formula for: Test pass rate::$r = \frac{\text{tests passed}}{\text{tests run}} \times 100\%$
In $r = \frac{\text{tests passed}}{\text{tests run}} \times 100\%$, what does each symbol mean?::$r$ = percentage of tests passed
When do you use: Test pass rate?::Use for reporting progress. A rate of 100% does not prove that there are no faults.

## Key facts
#flashcards/oc/ch04/facts
What are the five stages of development in AQA?::Analysis, design, implementation, testing and evaluation.
Which type of error is `print("hi"` with no closing bracket?::A syntax error.
Which type of error is dividing by a variable that turns out to be 0?::A runtime error.
Which type of error is using + instead of - in a formula?::A logic error.
What is boundary data for the range 1 to 10?::0, 1, 10 and 11.
Which methodology is built around risk analysis?::The spiral model.
What is pair programming?::Two programmers at one computer, one writing code while the other reviews it, as used in extreme programming.
Alpha or beta: carried out by the company's own staff?::Alpha testing.
What is a breakpoint?::A marked line where the program pauses so that variables can be inspected.
What is a precondition?::Something that must be true before an algorithm starts, such as a list being sorted.
What is the difference between unit and integration testing?::Unit testing checks one module alone; integration testing checks that modules work together.

## Explain why
#flashcards/oc/ch04/why
Why are logic errors usually harder to find than syntax errors?::The program still runs and gives no error message, so the fault is only seen by comparing the output with what was expected.
Why should boundary data be used in testing?::Errors in comparisons, such as using < instead of <=, only show up at or next to the limits.
Why is the waterfall model unsuitable when requirements keep changing?::Each stage is finished before the next, so going back to change an early decision is slow and expensive.
Why is beta testing useful even after thorough alpha testing?::Real users have different hardware and use the software in ways that the developers did not expect.
Why can testing never prove that a program has no faults?::There are too many possible inputs and paths to try them all, so an untested one could still fail.

## True or false
#flashcards/oc/ch04/truefalse
True or false: A program with a syntax error can still run up to the end and give a wrong answer.::False. Code with a syntax error cannot be translated, so in Python the file does not start running at all.
True or false: Boundary data should include values just inside and just outside the limits.::True. This is where comparison mistakes are revealed.
True or false: Black-box tests are designed from the specification.::True. The tester does not need to see the code.
True or false: In agile development the user sees the product only at the end.::False. Working versions are shown frequently.
True or false: The spiral model includes risk analysis in every cycle.::True. That is its main feature and suits high-risk projects.
True or false: If all tests pass, the program is proved correct.::False. Testing covers only some inputs, so faults may remain.
True or false: A trace table can be used to work out the purpose of an algorithm.::True. Following the variables often shows what the final result means.

## Quick questions
#flashcards/oc/ch04/mcq
A program should accept whole numbers from 5 to 20 inclusive. Which is a boundary value that should be rejected?::21 (21 is just outside the upper limit. 5 and 20 are boundary values that should be accepted.)
Which project suits the waterfall model best?::A project with fixed, fully known requirements (Waterfall works when going back to earlier stages is unlikely.)
Code runs without stopping but prints the wrong total. Which kind of error is it?::Logic error (The program was translated and did not crash, so the fault is in the logic.)
Which kind of testing needs access to the source code?::White-box testing (White-box tests are chosen to exercise the paths through the code.)
A tube map that ignores real distances is an example of what?::Abstraction (Unneeded detail has been removed.)
Which activity belongs to the analysis stage?::Interviewing users to find requirements (Analysis finds out what the system must do; design decides how.)
A company gives an almost finished game to 500 members of the public. What is this called?::Beta testing (Real users outside the company try the product before full release.)
A new tax law means payroll software must be changed. Which maintenance is this?::Adaptive (Adaptive maintenance responds to a change in the environment.)

## Cause and effect
#flashcards/oc/ch04/cause
What does this lead to: Requirements are written in vague words such as "fast"?::Nobody can test whether they have been met.
What does this lead to: Only normal data is used in testing?::Faults at the limits and with invalid input are missed.
What does this lead to: A change is needed late in a waterfall project?::Earlier stages must be repeated, which is slow and costly.
What does this lead to: A fault is corrected without running the old tests again?::A new fault caused by the change may go unnoticed.
What does this lead to: A program is released with no documentation?::Maintenance takes longer because the code is hard to understand.
What does this lead to: Users give feedback after every short iteration?::Misunderstandings are found early, when they are cheap to put right.

## Common mistakes
#flashcards/oc/ch04/mistakes
What is wrong with: "Boundary data for 1 to 10 is just 1 and 10."::Include the values just outside as well: 0 and 11 should be rejected.
What is wrong with: "A logic error makes the program crash."::A crash is a runtime error. A logic error gives a wrong result while the program keeps running.
What is wrong with: "Beta testing is done by the programmers."::In-house testing is alpha. Beta testing is done by real users outside the company.
What is wrong with: "Black-box testing checks every path in the code."::That is white-box testing. Black-box testing uses only inputs and outputs.
What is wrong with: ""Enter 5" is a complete test."::A test also needs a reason and an expected result.

## Sequences
#flashcards/oc/ch04/order
Put in order: The waterfall model::Analysis of the requirements → Design of the solution → Implementation in code → Testing against the specification → Installation and evaluation → Maintenance
Put in order: Fixing a logic error::Notice that the output differs from the expected result → Reproduce the fault with a simple test → Set a breakpoint or make a trace table → Find the first point where a value is wrong → Correct the code → Run all the tests again

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
