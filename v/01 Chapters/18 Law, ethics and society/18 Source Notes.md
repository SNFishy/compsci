---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 18
page: "source"
tags: ["oc/ch18", "oc/source"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 18"]]})
```

> [!tabs]
> **Source** [[18 Simple Notes|Simple]] [[18 Derivations|Proofs]] [[18 Flashcards|Flashcards]] [[18 Practice Questions|Questions]] [[18 Exam Paper|Paper]] [[18 Definitions|Defs]] [[18 Equations|Eqns]] [[17 Source Notes|◀ 17]] [[19 Source Notes|19 ▶]]

# 18 · Law, ethics and society

> [!lede]
> The full notes for chapter 18, section by section. Open a section to read it, then tick it off.

> [!hero] Chapter 18 · Source Notes
> Written for this site from the AQA and OCR A-level Computer Science specifications; read alongside *Security Engineering* (Anderson) and Isaac Computer Science, with worked examples and exam links.

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 18, page: "Source"})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/recall", {chapter: 18})
```

## Contents
[[#18.1 Data protection|18.1]] · [[#18.2 Computer misuse|18.2]] · [[#18.3 Copyright, patents and software licences|18.3]] · [[#18.4 Surveillance and investigation|18.4]] · [[#18.5 Ethics, algorithms and work|18.5]] · [[#18.6 Society, culture and the environment|18.6]]

## 18.1 Data protection

> [!sec]- Read 18.1
> **Personal data** is any information that relates to an identified or identifiable living person, such as a name, an email address or location data. In the UK it is protected by the UK GDPR (the General Data Protection Regulation as kept in UK law) together with the **Data Protection Act 2018**, which fills in the details. The Data (Use and Access) Act 2025 has changed some of the rules in both. These notes are for study and are not legal advice.
>
> | Principle | Meaning |
> |---|---|
> | Lawfulness, fairness and transparency | have a valid legal reason and tell people what you do |
> | Purpose limitation | use data only for the purpose it was collected for, or a compatible one |
> | Data minimisation | collect only what is needed |
> | Accuracy | keep it correct and up to date |
> | Storage limitation | do not keep it longer than needed |
> | Integrity and confidentiality | keep it secure |
> | Accountability | be able to show that you follow the other principles |
>
> A **data controller** decides why and how personal data is processed. A **data processor** handles data on the controller's behalf, such as a cloud provider. A **data subject** is the person the data is about.
>
> People have rights, including the right to be informed, to see their data (normally within one month), to have errors corrected, to have data erased in some cases, to object to its use, and to have safeguards when important decisions are made only by a computer. Some data, such as health, ethnicity and biometric data used to identify someone, is **special category data** and needs extra protection.
>
> A breach that is likely to put people at risk must be reported to the regulator within 72 hours of the organisation becoming aware of it, where feasible. The regulator is the Information Commission, which took over from the Information Commissioner on 30 September 2026 (exam materials written earlier say the Information Commissioner's Office, or ICO). For the most serious failures the maximum fine is £17.5 million or 4% of annual worldwide turnover, whichever is higher.
>
> > [!example] Which fine limit applies?
> > A company has an annual worldwide turnover of £900 million.
> > 4% of £900 million is £36 million.
> > £36 million is higher than £17.5 million, so the maximum is £36 million.
> > For a turnover of £100 million, 4% is only £4 million, so the maximum would be £17.5 million.


## 18.2 Computer misuse

> [!sec]- Read 18.2
> The **Computer Misuse Act 1990** made hacking a crime in its own right. Its main offences are:
>
> | Section | Offence |
> |---|---|
> | 1 | unauthorised access to computer material |
> | 2 | unauthorised access with intent to commit or help commit a further offence |
> | 3 | unauthorised acts with intent to impair, or being reckless about impairing, the operation of a computer |
> | 3ZA | unauthorised acts causing, or creating a risk of, serious damage |
> | 3A | making, supplying or obtaining tools for use in these offences |
>
> The word to look for is **unauthorised access**, meaning use that the person is not entitled to and knows they are not entitled to. Guessing a friend's password and looking at their account is a section 1 offence, even if nothing is changed. Doing the same to commit fraud is section 2. Spreading a virus or running a denial of service attack is section 3. Sections 3A and 3ZA were added later, in 2006 and 2015 legislation.
>
> > [!example] Applying the Act
> > A student finds a teacher's password on a note, logs in and changes a mark.
> > Logging in without permission is unauthorised access (section 1).
> > Changing the mark is an unauthorised act that affects the reliability of data (section 3).
> > The fact that the password was easy to find makes no difference, because permission is what counts.
>
> A **penetration tester** attacks a system to find weaknesses, but with written permission from the owner that sets out what may be tested. Without that permission the same actions could be a crime, whatever the motive.


## 18.3 Copyright, patents and software licences

> [!sec]- Read 18.3
> The **Copyright, Designs and Patents Act 1988** protects original work, including computer programs, which are treated as literary works. Copyright is automatic: it applies as soon as the work is recorded, with no need to register. For literary works it normally lasts for the life of the author plus 70 years, counted to the end of the calendar year. Without permission it is not allowed to copy, adapt, distribute or publicly share the work.
>
> There are limited exceptions. A lawful user of a program may make a necessary backup copy, and may in some conditions decompile it to make another program work with it.
>
> **Copyright** protects the expression of an idea, such as the actual code, but not the idea or algorithm itself. A **patent** protects an invention, must be applied for, and lasts up to 20 years. In the UK patents are mostly governed by the Patents Act 1977, and a computer program "as such" cannot be patented.
>
> | Licence | What you may do |
> |---|---|
> | Proprietary | use it under the terms of the licence, normally without the source code |
> | Open source | see, change and share the source code |
> | Copyleft (such as the GPL) | the same, but distributed versions must keep the same licence |
> | Freeware | use it at no cost, usually without the source code |
>
> **Open source software** is still protected by copyright. The licence is what gives you permission, and its conditions must be followed.


## 18.4 Surveillance and investigation

> [!sec]- Read 18.4
> The **Regulation of Investigatory Powers Act 2000** (RIPA) sets rules for how public bodies, such as the police and intelligence services, may carry out surveillance and investigation. Its purpose is both to allow these powers and to limit them: their use must be authorised, necessary and proportionate. It covers directed and intrusive surveillance and the use of informants. It also lets authorities require a person to hand over an encryption key or readable data, and refusing can be an offence.
>
> Many of RIPA's original rules on intercepting communications and on obtaining communications data have been replaced by the **Investigatory Powers Act 2016**. That Act also lets the government require telecommunications operators to keep records of internet connections for up to 12 months. OCR names RIPA in its specification, so learn what RIPA was made for and mention that parts have been superseded.
>
> **Communications data** is the "who, when, where and how" of a message, but not its content. It can still reveal a great deal, as this small example shows.
>
> ```python
> calls = [("A", "clinic"), ("A", "clinic"), ("B", "friend"), ("A", "lawyer")]
> seen = {}
> for person, number in calls:
>     seen.setdefault(person, []).append(number)
> print(seen["A"])   # ['clinic', 'clinic', 'lawyer']
> ```
>
> The debate is about balance. Supporters say that these powers help to prevent serious crime. Critics say that wide collection of data affects everyone's privacy, that information may be misused, and that weakening encryption for investigators weakens it for criminals to exploit too.


## 18.5 Ethics, algorithms and work

> [!sec]- Read 18.5
> An action can be legal and still be unethical, and laws often lag behind technology. An **ethical issue** is a question about what is right or wrong, and it is judged by its effects and by principles such as fairness, honesty and consent.
>
> An **automated decision** is one made by a computer with no meaningful human involvement, such as refusing a loan. It can be fast and consistent, but it may be hard to explain, and it can copy unfairness from past data. **Algorithmic bias** is a pattern of unfair results for some groups, often caused by training data that does not represent everyone.
>
> > [!example] Checking for unequal results
> > A program shortlists 30 of 60 applicants from group X, and 10 of 40 from group Y.
> > Rate for X: 30 ÷ 60 = 0.5. Rate for Y: 10 ÷ 40 = 0.25.
> > The ratio is 0.25 ÷ 0.5 = 0.5, so group Y is chosen half as often.
> > This does not prove unfairness by itself, but it is a reason to look at the data and the method.
>
> ```python
> def rates(results):
>     return {g: round(sum(r) / len(r), 2) for g, r in results.items()}
>
> print(rates({"X": [1, 1, 0, 1], "Y": [0, 1, 0, 0]}))   # {'X': 0.75, 'Y': 0.25}
> ```
>
> **Artificial intelligence** also raises the question of who is responsible for a mistake: the developer, the company using it or the user. In the workplace, automation removes some jobs, changes many and creates others. The gains and the losses often fall on different people, so training and support matter. Software developers have special responsibility, because one design choice can affect millions of users.


## 18.6 Society, culture and the environment

> [!sec]- Read 18.6
> The **digital divide** is the gap between people who have good access to technology and the skills to use it, and those who do not. It can be caused by cost, age, disability, language or location. As banking, health and government services move online, people without access can be shut out.
>
> Technology is used by people from many cultures. Good design considers character sets (Unicode rather than ASCII), layouts for languages read from right to left, and the fact that colours have different meanings: white is linked with weddings in some cultures and with mourning in others. Relying on colour alone also excludes colour-blind users. In Great Britain the Equality Act 2010 requires service providers to make reasonable adjustments for disabled people, and this applies to websites and apps.
>
> **Censorship** is the blocking or control of information. It may protect children or reduce harmful content, but it may also limit free speech, and it raises the question of who decides. Social media makes it easy to share news and to organise, and equally easy to spread false information or to abuse others.
>
> | Environmental harm | Way to reduce it |
> |---|---|
> | Electricity for data centres and devices | efficient hardware, renewable energy, sleep modes |
> | **E-waste**, unwanted electronic equipment that may contain toxic materials | repair, reuse and proper recycling |
> | Mining of rare metals | longer-lasting products and recovery of materials |
>
> Technology also helps the environment, through remote meetings, smart heating, route planning and climate modelling.
>
> **Where the boards differ:** OCR names four Acts (data protection, computer misuse, copyright and RIPA) and lists topics such as automated decision making, censorship and colour paradigms. AQA asks for moral, ethical, legal and cultural issues and their consequences, without a fixed list of Acts. Both want arguments applied to a given situation, with points on more than one side.

## Key Terms

[[18 Definitions#Personal data|personal data]], [[18 Definitions#Data controller|data controller]], [[18 Definitions#Data subject|data subject]], [[18 Definitions#Data Protection Act 2018|data protection act 2018]], [[18 Definitions#Computer Misuse Act 1990|computer misuse act 1990]], [[18 Definitions#Copyright, Designs and Patents Act 1988|copyright, designs and patents act 1988]], [[18 Definitions#Regulation of Investigatory Powers Act 2000|regulation of investigatory powers act 2000]], [[18 Definitions#Open source software|open source software]], [[18 Definitions#Proprietary software|proprietary software]], [[18 Definitions#Algorithmic bias|algorithmic bias]], [[18 Definitions#Digital divide|digital divide]], [[18 Definitions#E-waste|e-waste]], [[18 Definitions#Censorship|censorship]]

## Summary

The UK laws that apply to computing, and how to argue clearly about the effects of technology on people and the planet.

---
Worked problems are in [[18 Practice Questions]] and the chapter paper is [[18 Exam Paper]].

## Teach it back
```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/teachback", {chapter: 18})
```

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/readtrack", {ch: 18, page: "Source", compact: true})
```

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
