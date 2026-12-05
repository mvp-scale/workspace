# Pre-registration text: successor to I1b (crosswalk coverage). Draft by lane INT [S?], not filed, nothing run.

Old result stands: T185 (I1b) FAILED its floor, 171 of 329 rows (52.0%) with neither tool nor head against at most 50% (L3106, L3108, L3158). This text does not close, replace or re-score it. New task id: the next free id the kit gives at filing.

Blindness: NOT blind to the totals (171 of 329; 7 rows short, L3158). Blind to which rows those are: the drafter opened no crosswalk row of this set for this text.

Row set, fixed now: every row of projects/world-state/specs/field_crosswalk_v1.json with tool = none AND head = none, in file order, from the file as it is today (sha256 recorded below). All of them are attempted. No row is picked, skipped, reordered or added.

One change: a single added recipe table (new file), each recipe tied to a source (file:line or public open-licence set). It is written for the whole set, its sha256 is put in the ledger BEFORE the generator is run with it, and the generator is run once. No recipe is edited after any count is seen. A row with no sourced recipe stays none.

Reported: (a) rows with neither tool nor head / 329; (b) rows given a recipe / rows in the set; (c) rows given a recipe by field family; (d) rows with outside-gold truth (today 0, L3108 context); (e) tool and head cells changed outside the set (must be 0); (f) K01 negative control on a 148-key copy rejected.

Bar: the filed criterion unchanged (floor 50%, provisional, owner picks). No new bar is set here. A named recipe is not coverage: the status stays tool-recipe-named and unscored until I4/I5.

Fail and stop: share above the floor, or any (e) > 0. No second recipe table on this row set; a further try needs new evidence and a new id.

Open for the owner (not decided here): whether a count of named, unscored recipes is worth a round at all, and whether the floor is the right one.

Cap: 10 minutes CPU for generator and check. Outputs: new folder runs/pulse/int-i1b2/; v0 and v1 files untouched.

Row-set source sha256 (field_crosswalk_v1.json): 2e02d224805d064a8991530e771392ed7c338cbdc725e614d4517187be21a028
