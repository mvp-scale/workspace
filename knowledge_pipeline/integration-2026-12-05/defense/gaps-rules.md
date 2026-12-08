# Rules page: consolidation gap check (2026-12-08)

Sources: `/workspace/_remove/defense/rules/def.txt`, `/workspace/_remove/defense/rules/new.js`. MM3 run: MM3-0001 (`mm3local class`, quick, 9 yes/no + 2 decisions, file `req-gaps.yaml`).

**(a) Why the page exists:** Job decided 2026-12-08 (ledger L3848, 3 of 3 voters): "Rules: which ledger writing rules are broken"; brief section 7 (`tabs-redesign-brief-2026-12-08.md`) sets the inventory E1 to E10 and the dispositions.

**(b) Decisions a reader can make from the front** (tiles in new.js lines 11-14 and the hook line 15):
- How many writing warnings there are, and how many come from already-strict rules (line 11).
- How many rules are strict, and how many were promoted (line 12).
- How many rules could become strict, after leaving out the two kept-as-warning rules and the B-id-only rules (line 13).
- How many defects carry a severity (line 14; currently 0).
- Front does not name any broken rule. Which rule is broken, and how to fix it, is only in a closed fold.

**(c) Element table** (FRONT = rendered outside a fold; FOLD = only in a closed `details` fold; MISSING = not rendered):

| Element | Status | Evidence | Real loss? |
|---|---|---|---|
| E1 banner | FRONT | new.js L29 "Ledger process rules, kit v1.0. They check how tasks are written..." | no |
| E2 pass rate 48% | MISSING (figure); pointer only | new.js L29 "Task pass rate is a Work question." Target "Work header" not in these files | no by value (def.txt L35 says not a rules question); destination unverified |
| E3 warnings KPI | FRONT | new.js L11 `${total} warnings`, split "from rules already strict ... from warning-only rules" | no |
| E4 strict count | FRONT (count); names FOLD | count new.js L12; names new.js L23 (inside closed gStrict) | no |
| E5 could become strict | FRONT | new.js L13 `${readyOld.length} could become strict`; B-id split in L13 sub-line and L16 | no |
| E6 warnings by rule | FOLD | new.js L18-21 table, sorted, inside closed gRules | no (rule table is the disposition) |
| E7 defects matrix | FRONT (count); matrix removed by design | new.js L14 `0 defects recorded`; L27 text only inside closed gDef | no (def.txt L36: no question today) |
| E8 promoted chips | FOLD | new.js L23 `Promoted to strict (...)`, closed gStrict | no |
| E9 rule sheet | FOLD | new.js L18-20 `ruleTbl`, Fix and Tasks columns, closed gRules | no |
| E10 rail badge | MISSING from these files | rules() never renders it; MM3-0001 Q9 p(yes)=0.11 | unverified: the rail is outside new.js |

Value questions (def.txt 7.2): "which rule is broken, how to fix" (E6, E9) = FOLD only. "Which rule could become strict" (E5) = FRONT. "Which rules block a bad line" (E4, E8) = count FRONT, names FOLD. "Tasks passing review" (E2) = not a rules question, pointer only. "Open defects by severity" (E7) = no question today, count on front. "Anything on this tab?" (E10) = unverified.
Counts: FRONT 5 (E1, E3, E4, E5, E7), FOLD 3 (E6, E8, E9), MISSING 2 (E2 figure, E10).

**MM3 check, MM3-0001** (I read the p values as probability of yes; the tool output does not define them):
- Q1 E3 p=0.91 yes; Q2 E5 p=0.93 yes; Q4 E4 p=0.97 yes; Q7 E2 p=0.01 no; Q9 E10 p=0.11 no. Agrees with my reading.
- Q8 E7 matrix p=0.43 (unsure). I read no: the matrix is not drawn at all (new.js L27 is a sentence).
- SPLIT: Q3 E9 p=0.80 yes, Q5 E6 p=0.71 yes, Q6 E8 p=0.91 yes. MM3 reads these as on the front. I read them as FOLD: `grp()` at new.js L17 builds a `details` with no `open` attribute, so they are closed until clicked. Cite: MM3-0001, my reading: new.js L17-21, L23.
- The gate fail on moved-removed is expected: E2 and E10 are removed or unverified by design. Consensus SPLIT; I did not drill (one run only).
- Decisions: severity "low" p=0.28 (unsure); route "ship" p=0.78.

**(d) Subtitle consistency: NO.**
- Old shell subtitle (def.txt L4): "What the ledger rules caught, and what is still defective."
- Decided job (def.txt L7): "Rules: which ledger writing rules are broken."
- Job line on the new page (new.js L9): "This page answers: is the ledger being written properly, and which writing rules could become strict?"
- The old subtitle asks about caught and defective, the decided job asks about broken, and the page asks about could-become-strict. Three different questions.

**(e) REAL GAPS**
1. Page job text drifted from the decided job. def.txt L7 "which ledger writing rules are broken" vs new.js L9 "which writing rules could become strict?". Evidence: those two lines.
2. Shell subtitle still the old one and inconsistent with both jobs. Evidence: def.txt L4 vs L7 and new.js L9. Also new.js L15 says "The old tab shows...", which refers to the legacy tab on the new page.
3. The decided job's "which rule is broken" has no front answer. Tiles (new.js L11-14) name no rule; the answer is in the closed gRules fold (new.js L21, L18-20). Not a loss of data, but the front does not answer the decided job.
Not confirmed as losses, unverified from these two files: E10 rail badge (no render in new.js) and the E2 "Work header" target. Check the rail and Work code before calling either lost.
Minor, not a loss: E7 disposition asked for the header phrase "no defects recorded (0 tasks carry severity)"; new.js uses the tile "0 defects recorded" without the "0 tasks carry severity" wording.
No code was edited. No hosted calls.
