import yaml, os, shutil, subprocess, hashlib, glob
KP='/workspace/knowledge_pipeline'; P=KP+'/integration-2026-12-03/plan'; S='/tmp/claude-0/s/237903828459/scratchpad/i1a'; L=KP+'/.ledger'
def sha(): return hashlib.sha256(b''.join(open(f,'rb').read() for f in sorted(glob.glob(L+'/contract/**/*',recursive=True)) if os.path.isfile(f))).hexdigest()
def cp(*a): r=subprocess.run(['node',L+'/cp.mjs',*a],capture_output=True,text=True,cwd=L); return (r.stdout+r.stderr).strip().split('\n')[-2:]
before=sha()
for c in ('ok','neg'):
    d=S+'/'+c; shutil.copytree(L,d); shutil.copytree(P+'/contract-v2.0-draft',d+'/contract/v2.0')
    if c=='neg':
        p=d+'/contract/v2.0/journey.yaml'; j=yaml.safe_load(open(p)); n=len(j['domains']); j['domains']=[x for x in j['domains'] if x['id']!='D08']; yaml.safe_dump(j,open(p,'w'),sort_keys=False); print('neg domains',n,'->',len(j['domains']))
    print('==',c); print(*[x[:300] for x in cp('release','v2.0','--by','dry-run','--project',d)],sep='\n'); print(*[x[:300] for x in cp('check','--project',d)],sep='\n')
def ids(r):
    j=yaml.safe_load(open(r+'/journey.yaml'))
    return {('stage',x['id']) for x in j['stages']}|{('domain',x['id']) for x in j['domains']}|{('cap',f[:-5]) for f in os.listdir(r+'/capabilities') if f.endswith('.yaml')}
x,y=ids(L+'/contract/v1.0'),ids(P+'/contract-v2.0-draft'); print('v1.0 ids',len(x),'present in draft',len(x&y),'extra',sorted(y-x))
for s,a in (('lint/lint.py',P+'/contract-v2.0-draft'),('check_ids.py',P)):
    r=subprocess.run(['python3','-I',P+'/'+s,a],capture_output=True,text=True); print(s,'exit',r.returncode,r.stdout.strip().split('\n')[-1])
print('north-star first line:',open(P+'/contract-v2.0-draft/north-star.yaml').readline().strip())
print('real contract folder unchanged:',before==sha())
