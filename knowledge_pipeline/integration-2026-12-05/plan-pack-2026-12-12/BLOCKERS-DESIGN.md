# Why a card stops: blockers, barriers, boulders (design, 2026-12-15)

Owner ask: ledger L5010. Design only. Nothing here changes the ledger, the contract, cp.mjs, engine.mjs or viewer.html.
Written by one Opus design agent (read only). "My reading" marks my own reasoning; everything else cites a file or a ledger line.

## The answer in short

Every card that is not moving shows one **stop** right under its status: what kind it is, why, who can clear it, and the next move.
Most of this can be **worked out** by the page from data the ledger already holds. Only the owner holds and judgement calls must be **written** by an agent.
Smallest safe build (recommended): a new `stop` command in cp.mjs that writes an ordinary `note` line with a structured `stop` field, plus page logic that works out the rest. No new line kind and no contract release. It still needs the owner's yes, because it changes cp.mjs and viewer.html (L5010: "no change to the contract, engine or viewer until the owner says yes").

What the record shows today (facts):
- T295's "Needs" entry is **not** the blocker. T274 passed (L4284). The real stop is owner decision D80 (L4307: "SEAL-A stays held and unspent").
- The ledger already has a `block` line. cp.mjs reads its text: "NEEDS YOU…" shows as Needs you, "WAITING…" as Waiting, anything else as Parked (cp.mjs:155-157). That text already shows near the top of the card (viewer.html:1917-1924, the `t.detail` paragraph). T295 was never blocked, so its card shows only "1 of 4 steps done" (cp.mjs:159).
- A `block` line is only allowed on a card that is in progress (engine.mjs:199-200). An open card (T338, T339) cannot carry one.
- A card's "last line" time moves with every line, notes included (engine.mjs:323). T295 carries World news page notes (L4748 to L4780) and the owner's note L5010, so the 48-hour stale flag (engine.mjs:481) never fires on it.

## 1. The pattern

A **stop** is any reason the next step of a card cannot be taken now. Classify it by asking, in this order:

| Kind | One-line test | Example |
|---|---|---|
| **Waiting** (not a stop) | Is the only thing missing a card it needs, and is that card still alive (ready, in progress, or retrying)? Yes = Waiting. | T296 waits on T295 |
| **Boulder** | Does every way forward change live code, the contract, the engine, stored data, or more than this card's own capability? Yes = boulder. | Q36 lineage check fix (GO.md line 4: "live code, OWNER ONLY") |
| **Barrier** | Is there a way around that the rules allow and that touches only this card or its neighbours (rerun, refile, a workaround), at some cost? Yes = barrier. | T339 (below) |
| **Blocker** | Otherwise: no allowed move remains until a named person or event clears it. | T295, held by the owner (D80) |

"Waiting" already exists (cp.mjs:164) and needs no new word. One change: a card that waits on a card that **failed or was dropped** is not waiting. Nothing will ever arrive, so it is a stop (a "dead wait", my term).
A card that waits on a stopped card shows that card's stop through ("Waiting on T295, which is stopped by a blocker").
Warnings and an unpassed intake check are never stops (AGENTS.md rule 6).
"Parked" (a block line set by owner agreement, e.g. L4158) is a choice, not a stop. It keeps its label.

## 2. What a stop record carries

| Field | Meaning | Recorded or derived |
|---|---|---|
| kind | blocker, barrier or boulder | derived where a rule below applies; else recorded |
| at step | the step that cannot run (the next open step) | derived (engine `t.step`) |
| reason | one plain sentence | recorded; derived text for the derived cases |
| clears it | who or what: the owner, a named card, a dataset, a decision | recorded; derived for needs |
| next move + why | the recommended move and one reason | recorded; a fixed default for each derived case |
| way around + cost | for barrier and boulder: the detour and what it touches (card, component, live code, contract) | recorded |
| since | time of the line that set it | derived (line ts) |
| source | the line ids it rests on (decision, verdict, owner words) | recorded as evidence |

The page can work these out from existing data, so a card is never blank (my reading; all inputs exist in `view()`, cp.mjs:178-187):
- **Dead wait**: a need is failed with no retry, or dropped. Kind barrier. Next: "retry the needed card after a fix, or refile this card without it".
- **Inherited**: a need is itself stopped. Shows "Waiting on X, stopped: <X's reason>".
- **Owner block**: a `block` line that starts with NEEDS YOU. Kind blocker, cleared by the owner (cp.mjs:157).
- **Silent stop**: in progress, and no start, step or block line for more than 48 h, notes not counted. Shows "Stopped, no reason recorded: the holder must write one". This is the honest fallback for T295 today.
- **Ready to close**: every step done but not closed (viewer.html:696). This is not a stop. Next: "done with evidence, then a verdict by another agent".

The page **cannot** work out an owner hold. Decision lines carry no task id (contract/amendments.json A5), so D80 is invisible on T295. Owner holds must be recorded.

## 3. Three ways to build it

| | What it changes | Owner-only gates it touches | How it is undone |
|---|---|---|---|
| **1. Use `block` text as it is** | Nothing in code. Agents write `cp.mjs block T295 "NEEDS YOU: BLOCKER. Why … Clears … Next … Around …"`. | None in code. Writes ledger lines (in-method). | Another `start` line resumes the card (engine.mjs:194). The block line stays as history. |
| **2. `stop` command plus derived stops (recommended)** | cp.mjs: a `stop` command that writes kind `note` with a `stop:{kind,reason,clears,next,around,cost}` field, like the existing `engine` and `measure` commands (cp.mjs:247-248). `view()` adds a `stop` to each task, recorded or derived. viewer.html shows it. | Kit change to cp.mjs and viewer.html (owner yes, L5010). No contract release: the engine keeps extra fields (AGENTS.md line 93). | Revert two files. Lines already written stay readable as plain notes. |
| **3. New line kind `stop`** | engine.mjs KINDS (engine.mjs:10), contract rules/ledger.yaml `kinds`, a test. | Contract v2.1 release (owner only, AGENTS.md rule 2), plus an engine change. | A new contract version. Lines written under v2.1 stay in the ledger for good. |

Option 1 works today, but only on in-progress cards. It moves the card out of In progress, and the free text cannot be counted or linted.
Option 3 buys nothing over option 2 until we want the engine to **refuse** a card with no stop. That would be a warn-mode rule, and its meaning would go in a new contract version (AGENTS.md lines 93 and 95-104).

**Recommendation: option 2.** It works on open and in-progress cards (a note has no status check, engine.mjs:312). It reuses a pattern the kit already has. No contract release is needed.
Stopgap until the owner says yes: option 1 for T295 only. It needs no code, and the card would show the reason near its status at once.

**What would prove this wrong:** after the build, check every open card on the Work page. If any card that is not Ready and not Passed shows a blank stop, the design is wrong. It is also wrong if the owner still has to ask "why is this stopped" about any of the six cards below. If silent stops show up on more than one card within two weeks, agents are not recording stops. Then the rule has to be enforced, which means a contract version (owner decision).

## 4. Where it shows

Task sheet: replace the current `detail` line under the status chips (viewer.html, `taskSheet`) with a stop box. It sits above Why, Steps and Needs, never under History. The colour follows the kind: blocker red, barrier amber, boulder amber with a "big change" tag.

```
[In progress]  T295  · 1 of 4 steps
BLOCKER at step 3 · since 12 Dec (D80)
Why     The one-time test on never-used stories is held by the owner.
Clears  The owner, with one word: release or keep held.
Next    Write a fresh prediction (step 2 can run now), check the held
        stories are unspent, then ask the owner once.
Around  None within the rules.
```

Board tile: add one line under the current "T295 · 1 of 4 steps · last line …" (viewer.html:725):
`Blocker · owner hold · you`. For a waiting card: `Waiting on T295 (blocker)`. A blocker whose clearer is the owner goes in the Needs you column, which the page already fills from the stop tone (viewer.html:218).

## 5. The six open cards

| Card | State today (cp.mjs view) | Kind | Reason (source) | Clears it | Recommended next move |
|---|---|---|---|---|---|
| T295 | In progress, 1 of 4 | **Blocker** at step 3 | The one-time run on the held stories is held by the owner: D80 at L4307, owner words L4302. Step 2 is not blocked: a prediction already exists (L4407) and GO.md line 6 asks for a fresh one. | Owner | Write step 2 now. Check seal-a.ids is unspent. Ask once: "release SEAL-A for T295, yes or no". GO.md line 6 records the 1-3-1 vote for this, 3 of 3. |
| T296 | Waiting on T295 | Waiting (inherits T295's blocker) | Needs T295 passed. That rule is enforced (decision L802). | T295 passing | None until T295 moves. Also, the intake check says fail (L4396): reword before start. |
| T297 | Waiting on T296 | Waiting (inherits). Its own step 2 is the owner's answer, so a **blocker by design** later. | Needs T296 (L4397). The card is the owner's rule for new topics. | T296, then the owner | None now. When it opens, send the one-message brief. |
| T298 | Waiting on T295 | Waiting (inherits) | Needs T282 (passed, L4436) and T295 (L4399). | T295 passing | None until T295 moves. |
| T338 | **Ready** (no needs) | **No stop** (my reading, unsure) | D82 (L4854) gates a **live** change of the store. This card only writes a plan: its steps are lists (L4861). Its why says "needs the owner's yes", which I read as applying to the change list it produces. GO.md lines 2-3 call it owner-gated. | n/a | Start it as a read-only plan. Ask the owner only at the change list. If the owner meant the plan itself, it is a blocker (owner). |
| T339 | Waiting on T335 | **Barrier** (dead wait; unsure between barrier and blocker) | Needs T335 passed (enforced, L802), but T335 failed (L4947). Needs cannot be reworded (engine.mjs:236-239, 367). | A rule-allowed detour | Two ways around: (a) drop T339 and refile it with no need on T335, or needing T342/T344 (both passed), since the walker uses stored concepts, not the page; (b) a post-mortem with resolution `retry` on T335 (engine.mjs:363) after T344 gave the resource concepts names and sources (GO.md line 3). Prefer (a): fail-review.md line 8 says a fix is a new card, not a rerun. GO.md line 4 records "finished cards are not reopened". Cost: one card, no code. |

No open card is a boulder today. The nearest boulders are outside the six cards: the Q36 check fix and the T341 placement fix. Both are live code, owner only (GO.md lines 3-4).

## 6. Keeping a stop honest

- A stop clears when its cause clears. Derived stops are rebuilt on every page load. A recorded stop clears on the next start, step, done, verdict or drop line on the card, or on `stop --clear`.
- A stop counts age only from lines that move the card (start, step, block, stop, done). Notes do not count. T295 shows why: unrelated notes keep it looking fresh (engine.mjs:323).
- Stale stop: a recorded stop older than 7 days (provisional, owner may change), with no new line from its clearer, shows a warning: "stale stop: recheck the reason".
- Lint idea: a read-only `stop_lint.py`, or a section in `cp.mjs check`. It lists (1) silent stops, (2) dead waits, (3) stale stops, and (4) stops whose cause looks cleared: a need now passed, or a decision line after `since` that cites the stop's source. It writes nothing.

## 7. Questions for the owner (max 3)

1. **Build option 2?** That is a `stop` command in cp.mjs plus the stop box on the page: two kit files, no contract release. Recommend yes. It is the smallest change that covers open cards, and it reuses the `engine`/`measure` note pattern (cp.mjs:247-248). Source: L5010.
2. **What releases D80?** D80 (L4307) says only "held and unspent", with no release condition, so no agent can write T295's "clears it" beyond "the owner". Recommend: release after a fresh prediction and an unspent check, as the 1-3-1 vote found (GO.md line 6, 3 of 3).
3. **T339: refile or retry?** Recommend refiling T339 with no need on T335. A fix is a new card (methods/fail-review.md line 8), and the walker needs stored concepts, not the map page. Sources: L4863, L4947, L4948.
