#!/usr/bin/env python
"""T237 Q23: tokenizer parity, training tokenizer (transformers AutoTokenizer, fast) vs runtime tokenizer
(tokenizers Rust, tokenizer.json, as in probes/cpu_engine.py and newsreader/bitmob/bench.py), e5-small-v2.
Items: pool_train.jsonl text (whitespace-collapsed, first 1200 chars, as train_ft2.py clean()). Compares ids AND offsets, no
special-token-free quirks: both with special tokens, truncation 512. Prints counts only (no text).
Usage: CUDA_VISIBLE_DEVICES= HF_HUB_OFFLINE=1 python -I q23_tokenizer_parity.py"""
import os, json, re
os.environ['HF_HOME'] = '/workspace/data/hf'; os.environ['HF_HUB_OFFLINE'] = '1'
from tokenizers import Tokenizer
from transformers import AutoTokenizer
from huggingface_hub import hf_hub_download
M = 'intfloat/e5-small-v2'
rt = Tokenizer.from_file(hf_hub_download(M, 'tokenizer.json')); rt.enable_truncation(512)
hf = AutoTokenizer.from_pretrained(M)
items = [json.loads(l) for l in open('/workspace/knowledge_pipeline/projects/world-state/data/pool_train.jsonl', encoding='utf-8')]
bad = []; n = 0
for x in items:
    t = re.sub(r'\s+', ' ', x['text'])[:1200]
    if not t: continue
    n += 1
    a = hf(t, truncation=True, max_length=512, return_offsets_mapping=True)
    b = rt.encode(t)
    if a['input_ids'] != b.ids or [tuple(o) for o in a['offset_mapping']] != [tuple(o) for o in b.offsets]: bad.append(x['id'])
print('n_in', n, 'n_pass', n - len(bad), 'value', round((n - len(bad)) / n, 6), 'threshold 100%', 'verdict', 'PASS' if not bad else 'MISS', 'mismatch_ids', bad[:10])
