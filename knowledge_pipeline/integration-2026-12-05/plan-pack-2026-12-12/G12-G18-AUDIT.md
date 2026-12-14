# G12 and G18 audit (T319, 2026-12-13): what truth data exists for contradictions and concepts
Read only. Every count below was read from the disk during this audit (python and ls, 2026-12-13 about 23:20 local).

## G12 contradictions never scored
| Candidate | What the disk holds | Can it score our contradiction rule? |
|---|---|---|
| data/sources/snli | an empty folder: 0 files | no |
| data/probe-runs-v2/jev-nli_snli | a hosted-model probe run: results.jsonl 90 lines, ledger.jsonl 181 lines, 536 KB in all | no: 90 model answers, not a labelled set |
| data/sources/contractnli (ContractNLI, CC BY 4.0) | 71 MB contract-nli folder; dev set 61 documents with 1,037 labelled annotations: Entailment 519, Contradiction 95, NotMentioned 423 | not as news truth: it is contract text, a different domain from news claims |
| NLI models (DeBERTa MNLI, FEVER, ANLI) in data/hf/hub | models, no labelled pairs | no |
Result: no news-domain contradiction truth is on disk. G12 needs a public NLI-style set (SNLI, MNLI or similar, free licence): a download, owner batch. The pipeline's contradiction rule works on claim edges inside an event, so scoring on sentence pairs would also need an adapter.

## G18 concepts have no truth set
| Candidate | What the disk holds | Can it give concept truth? |
|---|---|---|
| WordNet, data/ontology_src/wordnet | 18 files including index.noun and the noun data files, licence file present | yes, in part: the noun hierarchy gives a class for a concept word; an adapter from the ladder's concepts to synsets would be needed |
| Wikidata cache, data/anchors/wikidata_cache | 614 name files (name to entity id and a short description) | no: 0 of the 614 files mention P31 or 'instance of', so there are no class links |
| data/ontology_src/wikidata | iptc_wd_slice.json only | no (a slice for topics, not concept classes) |
Result: G18 may be scorable on this machine with WordNet, without a download; the first step is an adapter test on a sample of ladder concepts (how many map to one WordNet noun class).
