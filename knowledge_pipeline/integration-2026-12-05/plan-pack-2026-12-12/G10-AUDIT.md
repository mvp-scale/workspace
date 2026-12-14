# G10 audit (T318, 2026-12-13): what outside truth exists for facts, dates, spans, names and identity
Read only. Search: data/, models/, knowledge_pipeline/projects, knowledge_pipeline/data, depth 4, for timebank, tempeval, timeml, carb, few-nerd, ecb, maven, openie, conll, ontonotes. Counts and ledger lines only.

| Fact type | Outside truth on disk | Score already in the ledger | Ledger line | Still missing |
|---|---|---|---|---|
| Who-did-what facts (triples) | CaRB, data/anchors/carb (dev.tsv, test.tsv, LICENSE); 634 test sentences, 2713 gold triples | F1 0.565, precision 0.679, recall 0.484, in-house scorer, pass line 0.543 met | L3696 | the official CaRB matcher; an unseen-name split |
| Names (entity typing, unseen names) | Few-NERD, data/external/few-nerd and data/anchors/few_nerd | span score 0.5957 against a bar of 0.6126 (7,087 true of 11,640 predicted, 12,153 gold): FAILS its bar; the note marks the match rule UNSURE (two scorers, not confirmed to agree) | L3668 | a better typing head (gap G8) |
| Identity and same-event | ECB+, data/probe-runs-v2/t286-ecbplus-tools | developments F1 0.7049 against headline-only 0.7776 on ECB+ test, try 2 of 2 (earlier try L3041); FAILED both bars | L3043 | a join rule that beats headline-only |
| Events and factuality | MAVEN-FACT, data/anchors/maven_fact (train and valid files) | not quoted here | none cited | not part of G10 as worded |
| Amounts | none found | internal only: 3,768 of 3,893 amounts pass all four text checks (96.8 percent); not outside truth | L4643 | a public set with quantities |
| Dates | none found (no TimeBank, TempEval or TimeML anywhere searched) | internal only: dates valid 0.909 under the validator; not outside truth | L959 | a public time-expression set (my reading: a download, owner batch) |
| Spans (quote equals its source slice) | the article text itself (internal by nature) | 2,971 placed words keep their surface text and none differs from its slice in fresh window 109 (T311 verdict pass, L4586); the 382 of 4,893 quote misses were a lemma-versus-surface label, with a named cause for all 382 (T306 verdict pass, L4524) | L4581, L4586, L4519, L4524 | nothing for new windows (older saved windows 107 and 108 still lack the field) |

Reading: G10 'facts, dates, spans, identity never scored' is stale for three of the six rows (who-did-what facts, names, identity are scored, two of them below their bars), closed for spans in new windows, and true for amounts and dates. The amounts and dates rows need a public set that is not on this machine; that is a download for the owner. Nothing here changes a score or live code.
