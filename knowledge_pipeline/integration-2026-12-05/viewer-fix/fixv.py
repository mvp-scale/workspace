import sys
p=sys.argv[1]; s=open(p).read()
def sub(a,b):
    global s
    assert s.count(a)==1,a[:70]; s=s.replace(a,b)
sub("['need', 'Needs you'], ['good', 'Passed']","['need', 'Needs you'], ['parked', 'Parked or failed · nothing for you'], ['good', 'Passed']")
sub("const grp = (t) => { if (t.status === 'completed') return 'done';","const grp = (t) => { if (t.status === 'completed') return 'done'; if (t.status === 'failed' || t.label === 'Parked') return 'parked';")
sub("const c = { good: 0, live: 0, need: 0, ready: 0, quiet: 0, done: 0, total: 0 }","const c = { good: 0, live: 0, need: 0, parked: 0, ready: 0, quiet: 0, done: 0, total: 0 }")
sub("class: `col t-${g === 'need' ? 'warn' : g}`","class: `col t-${g === 'need' ? 'warn' : g === 'parked' ? 'quiet' : g}`")
sub("['ready', 'ready'], ['quiet', 'quiet'], ['done', 'quiet']]","['ready', 'ready'], ['quiet', 'quiet'], ['parked', 'quiet'], ['done', 'quiet']]")
open(p,'w').write(s)
