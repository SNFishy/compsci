---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 4
page: "source"
tags: ["oc/ch04", "oc/source"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 4"]]})
```

> [!tabs]
> **Source** [[04 Simple Notes|Simple]] [[04 Derivations|Proofs]] [[04 Flashcards|Flashcards]] [[04 Practice Questions|Questions]] [[04 Exam Paper|Paper]] [[04 Definitions|Defs]] [[04 Equations|Eqns]] [[03 Source Notes|◀ 3]] [[05 Source Notes|5 ▶]]

# 4 · Testing and software development

> [!lede]
> The full notes for chapter 4, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 4 · Source Notes
> Written for this site from the AQA and OCR A-level Computer Science specifications; read alongside Isaac Computer Science, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 4, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 4})
```

## Contents
[[#4.1 Thinking about a problem|4.1]] · [[#4.2 The stages of development|4.2]] · [[#4.3 Development methodologies|4.3]] · [[#4.4 Kinds of error|4.4]] · [[#4.5 Choosing test data|4.5]] · [[#4.6 Testing strategies|4.6]] · [[#4.7 Trace tables and dry runs|4.7]]

## 4.1 Thinking about a problem

> [!sec]- Read 4.1
> Before any code is written the problem has to be understood and simplified. Both boards call this computational thinking.
>
> **Abstraction** means removing details that are not needed so that the important parts of a problem stand out. A map of an underground railway leaves out the true distances and shows only the connections. **Decomposition** means breaking a problem into smaller parts that can be solved separately. Each part then becomes a subroutine or a module.
>
> OCR also asks about these ways of thinking:
> - **Thinking ahead** means identifying the inputs, outputs and preconditions of a solution before starting. A precondition is something that must already be true, such as "the list is sorted".
> - **Thinking logically** means finding the decision points and how they affect the flow.
> - **Thinking concurrently** means deciding which parts could be done at the same time.
>
> AQA uses finer terms. Representational abstraction removes unnecessary details; abstraction by generalisation groups things by common features to make a hierarchy; procedural abstraction turns a method into a named procedure; and **information hiding** conceals details of an object that are not essential. **Composition**, in this sense, means combining procedures or data objects to make larger ones.
>
> Planning can also use **caching**, which means storing a result or some data that is likely to be needed again so that it can be fetched quickly. The trade-off is extra memory, and the risk that the stored copy is out of date.


## 4.2 The stages of development

> [!sec]- Read 4.2
> Whatever method is used, the same kinds of work have to be done. AQA lists five stages: analysis, design, implementation, testing and evaluation.
>
> | Stage | Main activities | Output |
> |---|---|---|
> | Analysis | interviews, questionnaires, observation, studying documents | requirements specification |
> | Design | data structures, algorithms, modules, user interface | design documents, test plan |
> | Implementation | writing code and creating data files | working program |
> | Testing | running the test plan | test evidence, corrections |
> | Evaluation | comparing with the requirements | report, improvements |
>
> A **feasibility study** decides whether a project is worth starting. It looks at technical, economic, legal, operational and schedule questions, often remembered as TELOS.
>
> **Requirements** should be measurable, or it will not be possible to show that they were met. "The system must be fast" cannot be tested, while "a search of 10,000 records must finish within 2 seconds" can.
>
> After release comes **maintenance**, which means changing the software while it is in use. Corrective maintenance fixes faults, adaptive maintenance copes with a change such as a new law or operating system, and perfective maintenance improves speed or adds features. For long-lived software, maintenance often costs more than the first version, which is why readable code and documentation matter.


## 4.3 Development methodologies

> [!sec]- Read 4.3
> A **methodology** is a planned way of organising the stages of a project. OCR names several and expects you to choose between them.
>
> The **waterfall model** completes each stage in order, and each has to be signed off before the next begins. It is easy to manage and well documented, but users see nothing until late on and changes are expensive. It suits large, low-risk projects with stable requirements.
>
> **Agile methods** produce the software in short iterations, with working versions shown to the user frequently. They cope well with changing requirements, but need a committed user and produce less documentation. **Extreme programming** (XP) is an agile method that stresses code quality, using pair programming, frequent small releases and automated tests.
>
> The **spiral model** repeats a cycle of setting objectives, analysing risks, developing and testing, then planning the next cycle. It is built around **risk analysis**, so it suits large and risky projects, but it needs skilled and costly risk assessors.
>
> **Rapid application development** (RAD) builds prototypes that the user tries out, and refines them until they are accepted. It is good when requirements are unclear, but the final code may be less efficient.
>
> > [!example] Choosing a methodology
> > A start-up wants a phone app, and its ideas change weekly as users respond.
> > The requirements are unstable, so waterfall is a poor fit.
> > The app is small and users are available, so an agile method suits it: release a basic version, collect feedback and repeat.


## 4.4 Kinds of error

> [!sec]- Read 4.4
> A **syntax error** breaks the grammar rules of the language, so the program cannot be translated. A missing colon after `if x > 3` is one. A **runtime error** happens while the program is running and makes it stop, such as dividing by zero or using an index that is out of range. A **logic error** lets the program run but gives the wrong result, for example using `<` instead of `<=`.
>
> Logic errors are the hardest to find, because the computer gives no message. Here is one, with a test that shows it up:
>
> ```python
> def is_adult_wrong(age):
>     return age > 18        # logic error: 18 should count
>
> def is_adult(age):
>     return age >= 18
>
> for age in (17, 18, 19):
>     print(age, is_adult_wrong(age), is_adult(age))
> # 17 False False
> # 18 False True
> # 19 True True
> ```
>
> Testing only with 5 and 50 would have missed the fault. The mistake is at the boundary, which is where most comparison errors are.
>
> An integrated development environment (IDE) helps in the hunt. A **breakpoint** pauses the program at a chosen line so that variables can be inspected. **Stepping** runs one line at a time. A **watch** shows the value of a variable as it changes. Other IDE features help to prevent errors in the first place: syntax highlighting, autocompletion, error underlining and automatic indentation.


## 4.5 Choosing test data

> [!sec]- Read 4.5
> Testing can show that faults are present, but it can never prove that there are none, because there are far too many possible inputs. The aim is to choose a small set of data that is likely to reveal faults.
>
> **Normal data** is typical valid input that the program should accept and process correctly. **Boundary data** lies at or just either side of the limits of what is allowed. **Erroneous data** is input that the program should reject, such as a value out of range or of the wrong type.
>
> > [!example] Test data for a mark from 0 to 100
> > Normal: 45 (accept).
> > Boundary: 0 and 100 (accept), $-1$ and 101 (reject).
> > Erroneous: 250 and "abc" (reject).
> > The two values either side of each limit catch a `<` written in place of `<=`.
>
> A **test plan** sets out each test with its purpose, the data, the expected result and, later on, the actual result. The expected result must be written before the test is run, or it is too easy to accept whatever appears.
>
> The checks can be automated, so that they are run again after every change:
>
> ```python
> def valid_mark(m):
>     return isinstance(m, int) and 0 <= m <= 100
>
> tests = [(45, True), (0, True), (100, True), (-1, False), (101, False), ("abc", False)]
> passed = 0
> for data, expected in tests:
>     if valid_mark(data) == expected:
>         passed += 1
> print(passed, "of", len(tests), "passed")   # 6 of 6 passed
> ```


## 4.6 Testing strategies

> [!sec]- Read 4.6
> **Black-box testing** checks that the outputs are correct for given inputs, without looking at the code. The tests come from the specification. **White-box testing** uses knowledge of the code to make sure that every path through it is tested. A black-box test may miss a branch that is rarely used, and a white-box test may miss a requirement that was never coded, so both are needed.
>
> Testing also happens at different scales. **Unit testing** checks each subroutine or class on its own. **Integration testing** checks that modules work together, and system testing checks the complete program. **Acceptance testing** lets the customer check that the software meets the requirements.
>
> **Alpha testing** is carried out inside the company by its own staff on an early version. **Beta testing** gives a nearly finished version to a limited group of real users outside the company, who report problems found on their own hardware and in ways of working that the developers did not think of.
>
> A program with $n$ independent yes/no decisions one after another has $2^n$ routes through it, so testing every path quickly becomes impossible: 20 decisions give over a million. Testers aim instead for every branch to be taken at least once. With independent decisions one after another, two tests may be enough for that: one making every condition true, and one making every condition false.


## 4.7 Trace tables and dry runs

> [!sec]- Read 4.7
> A **dry run** means working through an algorithm by hand, line by line, without a computer. A **trace table** records the value of each variable as it changes during a dry run. It is used to find logic errors and to work out what an unfamiliar algorithm does.
>
> Use one column for each variable, one for any condition and one for output. Write a new row when a value changes, and never go back to change an earlier row.
>
> ```python
> a, b = 18, 12
> while b != 0:
>     a, b = b, a % b
> print(a)          # 6
> ```
>
> > [!example] Tracing the loop above
> > Start: a = 18, b = 12.
> > Pass 1: a = 12, b = 18 MOD 12 = 6.
> > Pass 2: a = 6, b = 12 MOD 6 = 0.
> > The condition `b != 0` is now false, so the loop ends and 6 is output.
> > The algorithm finds the highest common factor of the two starting numbers (Euclid's algorithm).
>
> When you are asked for the purpose of an algorithm, trace it first, and then describe the overall result ("finds the highest common factor") and not the steps ("swaps a and b"). Always trace an edge case too: with b = 0 at the start the loop never runs and the answer is a, which is right.

## Key Terms

[[04 Definitions#Abstraction|abstraction]], [[04 Definitions#Decomposition|decomposition]], [[04 Definitions#Waterfall model|waterfall model]], [[04 Definitions#Agile method|agile method]], [[04 Definitions#Spiral model|spiral model]], [[04 Definitions#Syntax error|syntax error]], [[04 Definitions#Runtime error|runtime error]], [[04 Definitions#Logic error|logic error]], [[04 Definitions#Boundary data|boundary data]], [[04 Definitions#Erroneous data|erroneous data]], [[04 Definitions#Black-box testing|black-box testing]], [[04 Definitions#White-box testing|white-box testing]], [[04 Definitions#Beta testing|beta testing]], [[04 Definitions#Trace table|trace table]]

## Summary

Good software comes from a planned process, from understanding the problem to testing the solution with data chosen to make it fail.

---
Worked problems are in [[04 Practice Questions]] and the chapter paper is [[04 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 4})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 4, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
