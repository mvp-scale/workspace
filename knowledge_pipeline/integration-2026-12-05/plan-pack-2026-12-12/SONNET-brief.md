# Brief for the independent breakdowners (2026-12-12)
Read-only except your one output file. Do NOT write the ledger, commit, start services, call any hosted model or MM3, or print article text. Do NOT read OPUS-strategy.md (blind on purpose). CPU only. Rules: /workspace/CLAUDE.md.

Owner's words: the six remaining elements (T152, T153, T154, T155, T176, T181) are the right direction but too high level; they need the detail and the right goals; break down how to deliver each effectively on the ledger, token-efficient, using knowledge we already have, not guessing.

Read first (shared pack, do not re-read the raw ledger): this folder: INDEX.md, NORTHSTAR.md, GOALS-draft.md, T152.md T153.md T154.md T155.md T176.md T181.md. Then only: knowledge_pipeline/integration-2026-12-05/foundation/foundation-map.md sections 2, 3, 5; integration-2026-12-05/scripts/t152-clean-slice/report.md; integration-2026-12-05/t181-judges/judges.tsv; knowledge_pipeline/playbook/00-knowledge-pipeline-v1.md lines 279-325 (section 9). Cite ledger line ids or file:line for every fact; mark INFERRED otherwise.

For EACH of the six elements answer: (1) What do we already have on disk that applies (line ids or file:line)? (2) The goal in one plain sentence and which stage it moves. (3) The smallest set of work packages, with input, output and who (Haiku, Sonnet, main session, owner). (4) A pass line that could fail, written before any run and derived from a measured baseline. (5) Which data or runs can be shared with the other five elements? (6) What one-shot test data does it spend and how is that kept sealed? (7) What is truly owner-only under CLAUDE.md? (8) Which existing pass line cannot fail or has no measured basis? (9) What would you stop doing?

Then output, at the end of your file, YAML, one row per proposed ledger task:
{element, title<=60 chars, stage, goal<=120, acceptance<=200 (one failing condition, numbers + source line), steps:[2-4 items, each <=60 chars], who, cpu:yes/no, cost:low|med|high, depends_on, owner_only:yes/no, evidence:[line ids]}
Max 120 lines in the file. Reply with the path and a 4-line summary.
