---
cssclasses: ["oc-page", "oc-cards", "oc-site", "oc-book"]
chapter: 18
page: "flashcards"
tags: ["oc/ch18", "oc/flashcards"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 18"]]})
```

> [!tabs]
> [[18 Source Notes|Source]] [[18 Simple Notes|Simple]] [[18 Derivations|Proofs]] **Flashcards** [[18 Practice Questions|Questions]] [[18 Exam Paper|Paper]] [[18 Definitions|Defs]] [[18 Equations|Eqns]] [[17 Flashcards|◀ 17]] [[19 Flashcards|19 ▶]]

# 18 · Flashcards

> [!lede]
> 77 flashcards for chapter 18. Rate each card and it comes back when it is due.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/fcards")
```

> [!cardsrc] Card text for the Spaced Repetition plugin (hidden in reading view)

## Definitions
#flashcards/oc/ch18/definitions
Define: Personal data::Information that relates to an identified or identifiable living person.
Define: Data controller::The person or organisation that decides why and how personal data is processed.
Define: Data subject::The person that personal data is about.
Define: Data Protection Act 2018::The UK Act that works with the UK GDPR to control how personal data is used.
Define: Computer Misuse Act 1990::The UK Act that makes unauthorised access to, and unauthorised interference with, computers a crime.
Define: Copyright, Designs and Patents Act 1988::The UK Act that gives creators, including programmers, control over copying of their work.
Define: Regulation of Investigatory Powers Act 2000::The UK Act that sets rules for surveillance and investigation by public bodies.
Define: Open source software::Software whose licence lets anyone see, change and share the source code.
Define: Proprietary software::Software whose owner keeps control, normally by licensing its use and not sharing the source code.
Define: Algorithmic bias::Unfair results for some groups that come from the data or the design of an algorithm.
Define: Digital divide::The gap between people who have access to technology and the skills to use it, and those who do not.
Define: E-waste::Unwanted electrical and electronic equipment, which may contain toxic or valuable materials.
Define: Censorship::The blocking or control of information that people can see or share.

## Name the term
#flashcards/oc/ch18/terms
Which term means: Information that relates to an identified or identifiable living person.::Personal data
Which term means: The person or organisation that decides why and how personal data is processed.::Data controller
Which term means: The person that personal data is about.::Data subject
Which term means: The UK Act that works with the UK GDPR to control how personal data is used.::Data Protection Act 2018
Which term means: The UK Act that makes unauthorised access to, and unauthorised interference with, computers a crime.::Computer Misuse Act 1990
Which term means: The UK Act that gives creators, including programmers, control over copying of their work.::Copyright, Designs and Patents Act 1988
Which term means: The UK Act that sets rules for surveillance and investigation by public bodies.::Regulation of Investigatory Powers Act 2000
Which term means: Software whose licence lets anyone see, change and share the source code.::Open source software
Which term means: Software whose owner keeps control, normally by licensing its use and not sharing the source code.::Proprietary software
Which term means: Unfair results for some groups that come from the data or the design of an algorithm.::Algorithmic bias
Which term means: The gap between people who have access to technology and the skills to use it, and those who do not.::Digital divide
Which term means: Unwanted electrical and electronic equipment, which may contain toxic or valuable materials.::E-waste
Which term means: The blocking or control of information that people can see or share.::Censorship

## Equations
#flashcards/oc/ch18/equations
State the formula for: Highest possible data protection fine::$F_{\max} = \max(17.5,\ 0.04\,T)$
In $F_{\max} = \max(17.5,\ 0.04\,T)$, what does each symbol mean?::$F_{\max}$ = upper limit of the fine in millions of pounds, $T$ = annual worldwide turnover in millions of pounds
When do you use: Highest possible data protection fine?::Use for the most serious breaches of the UK GDPR. The actual fine is usually lower.
State the formula for: Selection rate ratio::$r = \frac{a_1 / n_1}{a_2 / n_2}$
In $r = \frac{a_1 / n_1}{a_2 / n_2}$, what does each symbol mean?::$a_1$ = number chosen from the group with the lower rate, $n_1$ = size of that group, $a_2$ = number chosen from the other group, $n_2$ = size of that group
When do you use: Selection rate ratio?::Use for comparing how an algorithm treats two groups. A value far below 1 needs investigating.
State the formula for: Energy used by a device::$E = \frac{P \times t}{1000}$
In $E = \frac{P \times t}{1000}$, what does each symbol mean?::$E$ = energy in kilowatt-hours, $P$ = power in watts, $t$ = time in hours
When do you use: Energy used by a device?::Use when estimating the effect of leaving computers switched on.

## Key facts
#flashcards/oc/ch18/facts
Name the seven data protection principles.::Lawfulness, fairness and transparency; purpose limitation; data minimisation; accuracy; storage limitation; integrity and confidentiality; accountability.
Within what time must a serious data breach be reported to the regulator?::Within 72 hours of becoming aware of it, where feasible.
Which Act makes unauthorised access to a computer a crime?::The Computer Misuse Act 1990.
How long does copyright in a literary work normally last in the UK?::The life of the author plus 70 years.
Do you have to register copyright in the UK?::No. It is automatic when an original work is recorded.
What does RIPA 2000 control?::The use of surveillance and investigation powers by public bodies.
What makes a penetration test legal?::Permission from the owner of the system before it starts.
What is the difference between copyright and a patent?::Copyright protects the expression of an idea automatically. A patent protects an invention and must be applied for.
What is special category data?::Sensitive personal data, such as health or ethnicity, that needs extra protection.
Give two causes of the digital divide.::Any two of: cost, age, disability, language, location, lack of skills.

## Explain why
#flashcards/oc/ch18/why
Why might an algorithm trained on past decisions be unfair?::Past decisions may contain human prejudice or leave out some groups. The algorithm learns these patterns and repeats them.
Why does the law require data minimisation?::Data that was never collected cannot be stolen, leaked or misused. It limits the harm if something goes wrong.
Why is looking at someone else's account an offence even if nothing is changed?::The Computer Misuse Act makes unauthorised access itself an offence. Damage is not needed.
Why do some people object to weakening encryption for the police?::A weakness that lets the police in can be found and used by criminals too. It reduces the privacy and security of everyone.
Why can a website that relies only on colour be a problem?::Colour-blind users may not see the difference, and colours have different meanings in different cultures.

## True or false
#flashcards/oc/ch18/truefalse
True or false: Data protection law applies only to data stored on computers.::False. It also covers personal data in organised paper filing systems.
True or false: Copyright protects an algorithm as an idea.::False. It protects the expression, such as the code, not the idea behind it.
True or false: An action can be legal but unethical.::True. The law sets minimum rules, and it can lag behind technology.
True or false: Running a denial of service attack is covered by the Computer Misuse Act 1990.::True. It is an unauthorised act that impairs the operation of a computer.
True or false: RIPA 2000 gives any company the right to read its customers' messages.::False. It is about the powers of public bodies and the limits on them.
True or false: People can ask an organisation for a copy of the personal data it holds about them.::True. This is the right of access.
True or false: A good motive makes unauthorised access legal.::False. Permission is what matters.

## Quick questions
#flashcards/oc/ch18/mcq
A shop asks for a customer's religion when they buy a kettle. Which principle is most clearly broken?::Data minimisation (The data is not needed for the purpose.)
A student uses a friend's password without permission and reads their messages, changing nothing. Which offence is this?::Unauthorised access under the Computer Misuse Act 1990 (Section 1 covers access alone.)
A programmer copies code from a proprietary product into their own app. Which Act applies most directly?::Copyright, Designs and Patents Act 1988 (Source code is protected as a literary work.)
Which statement about open source software is correct?::It is still protected by copyright and is used under a licence (The licence gives permission to view, change and share the code.)
A company has a worldwide turnover of £1,000 million. What is the upper limit for the most serious UK GDPR fine?::£40 million (4% of £1,000 million is £40 million, which is higher than £17.5 million.)
What was the main purpose of RIPA 2000?::To set rules for surveillance and investigation by public bodies (It both permits and limits these powers.)
Who is the data controller when a school pays a cloud company to store its pupil records?::The school (The school decides why and how the data is used. The cloud company is the processor.)

## Cause and effect
#flashcards/oc/ch18/cause
What does this lead to: Training data leaves out some groups?::The model may work badly or unfairly for them
What does this lead to: Personal data is kept for longer than needed?::More people are harmed if there is a breach
What does this lead to: Services move online only?::People without internet access are excluded
What does this lead to: Devices are replaced every two years?::The amount of e-waste rises
What does this lead to: Encryption is weakened for investigators?::Criminals may use the same weakness
What does this lead to: A tester has no written permission?::The test may be an offence under the Computer Misuse Act

## Common mistakes
#flashcards/oc/ch18/mistakes
What is wrong with: "Hacking is only illegal if you steal or damage something."::Unauthorised access alone is an offence under section 1 of the Computer Misuse Act.
What is wrong with: "Anything on the internet is free to copy."::Online work is protected by copyright unless a licence or exception allows copying.
What is wrong with: "The Data Protection Act protects all data."::It protects personal data, which relates to identifiable living people.
What is wrong with: "Computers make decisions without bias because they are machines."::They can learn and repeat bias from their data and design.
What is wrong with: "RIPA bans surveillance."::It allows public bodies to use surveillance powers, but under rules and with authorisation.

## Sequences
#flashcards/oc/ch18/order
Put in order: Responding to a personal data breach::Discover the breach and stop it from getting worse → Work out what data and which people are affected → Assess the risk to those people → Report it to the regulator within 72 hours if there is a risk → Tell the people affected if the risk to them is high → Record what happened and fix the cause
Put in order: Answering a Discuss question::Read the situation and pick out who is affected → Choose the laws and issues that are relevant → Make points in favour with a reason for each → Make points against with a reason for each → Reach a conclusion that follows from the points

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
