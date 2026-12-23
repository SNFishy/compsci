---
cssclasses: ["oc-page", "oc-site", "oc-book"]
chapter: 3
page: "derivations"
tags: ["oc/ch03", "oc/derivations"]
---

> [!site]
> [[00 Home|CompSci]] [[Search|Search chapters, definitions, formulae…]] **[[Chapters|Chapters]]** [[Trainers|Trainers]] [[Exam Prep|Exams]] [[Look Up|Look Up]] [[Explore|Labs]] [[Progress|Progress]]

```dataviewjs
if (!window.ocMathObs) { try { await dv.view("_Scripts/math"); } catch (e) {} }
if (!window.ocEmojiObs) { try { await dv.view("_Scripts/icons"); } catch (e) {} }
await dv.view("_Scripts/back", {"crumbs": [["00 Home", "⌂ Home"], ["Chapters", "Chapters"], [null, "Chapter 3"]]})
```

> [!tabs]
> [[03 Source Notes|Source]] [[03 Simple Notes|Simple]] **Proofs** [[03 Flashcards|Flashcards]] [[03 Practice Questions|Questions]] [[03 Exam Paper|Paper]] [[03 Definitions|Defs]] [[03 Equations|Eqns]] [[02 Derivations|◀ 2]] [[04 Derivations|4 ▶]]

# 3 · Proofs and Derivations

> [!lede]
> Every proof and derivation in chapter 3, step by step. Practise putting the steps in order in [[Build the Proof]].

## Tracing method look-up

> [!given] Start
> `P` defines `a()` returning 1 and `b()` returning `self.a() + 10`. `Q` inherits from `P` and overrides `a()` to return 5. The call is `Q().b()`.

1. The object is of class `Q`, so the search for `b` starts in `Q`.
2. `Q` has no `b`, so the search moves up to `P`, and that version runs.
3. Inside `b`, `self` is still the `Q` object.
4. So `self.a()` starts its search in `Q`, finds the overriding version there and returns 5.
5. `b` returns $5 + 10 = 15$.

> [!result] Result
> The result is 15, not 11, because look-up always starts from the object's own class.

## Turning a description into classes

> [!given] Start
> "A cinema has several screens. A 3D screen is a screen that also has a stock of glasses. Films are shown on screens."

1. Nouns suggest classes: `Cinema`, `Screen`, `Screen3D`, `Film`.
2. "Is a screen that also has" gives inheritance: `Screen3D` is a subclass of `Screen` with an extra attribute `glasses`.
3. "Has several screens", which cannot exist without the cinema, gives composition: `Cinema` contains a list of `Screen` objects.
4. A film exists whether or not it is being shown, so `Screen` has an aggregation link to `Film`.
5. Shared data such as `seats` goes in `Screen` so that both kinds of screen inherit it.

> [!result] Result
> One inheritance, one composition and one aggregation relationship.

> [!pagefoot]
> [[Chapters|← Back to Chapters]] [[00 Home|⌂ Home]]
