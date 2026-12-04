# Recon wave manifest (2026-12-03)

Coordinator session: Sonnet (digit from settings.json absent; unknown). 30 Haiku helpers (model haiku, effort inherited, level unknown), waves of 10 (crosswalk; outside truth + runnability + cards 1-3; cards 4-5 + join points). No helper spawned helpers. Helper output files are JSONL in /tmp/claude-0/-workspace/96db5fb6-16f4-432b-9649-e38551183f22/scratchpad/recon-wave/ and merged by gen/merge.py into RECEIPTS.csv.

| file | helper id | model | slice | MM3 ids |
|---|---|---|---|---|
| cw01.jsonl | a83f1fd0f2eac3c07 | haiku | crosswalk rows 2-34 | MM3-0809 |
| cw02.jsonl | ae3172a714b5ba883 | haiku | crosswalk rows 35-67 | MM3-0804 |
| cw03.jsonl | a7f3ee9704a1e7baf | haiku | crosswalk rows 68-100 | MM3-0805 |
| cw04.jsonl | ae9ea29aad4ee2d90 | haiku | crosswalk rows 101-133 | MM3-0802 |
| cw05.jsonl | a5166318e25b7ec2f | haiku | crosswalk rows 134-166 | MM3-0803 |
| cw06.jsonl | a16daed8aa7f1ee6d | haiku | crosswalk rows 167-199 | MM3-0807 |
| cw07.jsonl | a3191422854ec46b4 | haiku | crosswalk rows 200-232 | none (handed back early; no MM3 run) |
| cw08.jsonl | adeff298346affd2f | haiku | crosswalk rows 233-265 | MM3-0808 |
| cw09.jsonl | a9a2ad4556e200633 | haiku | crosswalk rows 266-298 | MM3-0811 |
| cw10.jsonl | a7fb645d6dfdc52af | haiku | crosswalk rows 299-330 | MM3-0810 |
| ot1.jsonl | a428426b3fcc485e1 | haiku | outside truth conditions | MM3-0846 |
| ot2.jsonl | a17cb503da2482946 | haiku | outside truth genre/direction | MM3-0847 |
| ot3.jsonl | ad4b202bd4e89102f | haiku | outside truth place/time | MM3-0839 |
| run1.jsonl | ab918cfa658c830cb | haiku | I4 data and harness | MM3-0842 |
| run2.jsonl | a740a983c2c93147b | haiku | reads.jsonl, t105/t212, I5 inputs | MM3-0845 |
| run3.jsonl | a4734bce66601146f | haiku | I6 census windows | none (request errors recorded) |
| run4.jsonl | a1459bc0146f54d37 | haiku | I4-I6 missing pieces | MM3-0838, MM3-0841 |
| cc1.jsonl | ab782b43a73ee7f5a | haiku | cards t105, keymap, concepts | MM3-0844 |
| cc2.jsonl | a2ceea45fc1d803e8 | haiku | cards consolidation, contract, developments | MM3-0840 |
| cc3.jsonl | ad172ac262020a012 | haiku | cards evidence-record, field-crosswalk, identity-join | MM3-0843 |
| cc4.jsonl | af006010af1d0c6de | haiku | cards ladder, ledger-kit, pointers | MM3-0851 |
| cc5.jsonl | ac37b439214492720 | haiku | cards router-decider, sighting-store, source-intake, tool-direction | MM3-0848 |
| jp1.jsonl | a9daf9a178e06b4b6 | haiku | join 1 research ledger | MM3-0858 |
| jp2.jsonl | a90a31dc36ec3b33a | haiku | join 2 viewer side files | MM3-0855 |
| jp3.jsonl | a3881ae01cab898f7 | haiku | join 3 routing numbers | MM3-0850, MM3-0852 |
| jp4.jsonl | a4b4106c9cb3ffc8b | haiku | join 4 env flags | MM3-0856, MM3-0857 |
| jp5.jsonl | a514f9f46604d46cd | haiku | join 5 engine key set | MM3-0853 |
| jp6.jsonl | acbd77e032bfc0ae1 | haiku | join 6 decider import | MM3-0849 |
| jp7.jsonl | a5b26a63ecf1fbd45 | haiku | join 7 sealed windows | MM3-0859 |
| jp8.jsonl | afd6d7ca9fde5a8e9 | haiku | joins 8+9 lexicons, contract ids | MM3-0854 |

Coordinator MM3 (local, mm3local): probe pilots MM3-0806, MM3-0812..0824 (first runs), MM3-0825..0837 (reuse reads), one per round Ipre, I0..I11.

Notes: (1) TaskStop on cw07 and cw10 was refused (not the owner of those agents); both then finished after a message asking them to wrap up. (2) The ListAgents tool was not available to the coordinator; liveness was checked from completion notifications for all 30 helpers. cw07 (a3191422854ec46b4) and jp7 (a5b26a63ecf1fbd45) reported leftover read-only background shell tasks (a grep, a hung dry run) at hand-back; their agent runs are complete. (3) cw07 and run3 ran no successful MM3 check; that is a gap in those slices. (4) Helpers wrote scratch request files in the scratchpad (jp4-mm3-run.txt, cw06-mm3-pilot.yaml, cw09-mm3.yaml, ot1-mm3-pilot.yaml, mm3-run4/): scratchpad only, nothing in the repo besides evidence/.

Final line: all 30 helpers delivered their hand-back; none is known to be running; no ledger, no hosted call, no GPU.
