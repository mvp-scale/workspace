# Acceptance criteria for a card

A card is judged by a different agent, against each criterion in its own words. So each criterion must be something a script prints or a person can count. This is the card-level method. (A longer method for trained classifiers sits in `.claude/skills/acceptance-criteria/SKILL.md`; use it for reader and label work.)

## The form: one test per line

> FAIL if <what is measured> is <worse than the bar> on <the set and its size>.

- **Starts with "FAIL if".** The line says what failure looks like, so it can be marked pass or fail with no judgment.
- **One test only.** Two tests joined by "or" are two criteria. At most 6 per card, 200 characters each.
- **A number and what it is out of.** "fewer than 300 of 300 stories finish", "more than 10 of every 100 stories", "by 2 or more standard errors". A plain fact with no number ends in "(yes/no)".
- **The bar has a basis, said in words.** "(the speed measured in the plan)", "(the old score)". A bar with no basis is marked "provisional" and says who may set it.
- **No ids, files, dates or links.** The files used go in the card's files list. The run id of the check goes in the intake.
- **A bar is never moved after a result.** Change the scope or the approach by a recorded decision instead.

## Why this form: MM3 can replay it

Each line names a measure, a bar and a set. A reviewer, or MM3 running yes/no questions over the run's saved output, can ask the same question again: "does the saved output show fewer than 300 of 300 finished?" That is why the numbers sit in the line and not in a linked file.

## Four questions the MM3 intake check asks of the card words

1. From the title and why alone, could a reader who has not seen the plan say what the card produces and why?
2. Does each step name a different output?
3. Can each criterion be marked pass or fail from a number the run prints?
4. Does any word need a glossary?

All four yes passes. Anything else: rewrite once, check again. See `.claude/skills/card-intake/SKILL.md`.
