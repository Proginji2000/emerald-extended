import json,re,sys,os,glob,subprocess
root=sys.argv[1]
def lines(p):
    return open(os.path.join(root,p),encoding='utf-8',errors='replace').read().split('\n')
out={}
# scripts
sc=[]
refcache={}
def refs(label):
    if label in refcache: return refcache[label]
    r=subprocess.run(['grep','-rIwc','--include=*.inc','--include=*.json','--include=*.c','--include=*.h','--include=*.s','--',label,'data','src','asm'],cwd=root,capture_output=True,text=True).stdout
    n=sum(int(l.rsplit(':',1)[1]) for l in r.split('\n') if ':' in l)
    refcache[label]=n-1  # definition
    return n-1
for p in sorted(glob.glob(root+'/data/**/*.inc',recursive=True)):
    rel=os.path.relpath(p,root); L=lines(rel); label=None
    for i,l in enumerate(L,1):
        m=re.match(r'^([A-Za-z0-9_]+)::?',l)
        if m: label=m.group(1)
        m=re.match(r'\s*(givemon|giveegg|setwildbattle|seteventmon)\s+(SPECIES_\w+)\s*(?:,\s*([^,\s@/]+))?(?:,\s*([^,\s@/]+))?',l)
        if m: sc.append(dict(cmd=m.group(1),species=m.group(2)[8:],level=m.group(3),item=m.group(4),file=rel,line=i,label=label,refs=refs(label) if label else None))
out['script']=sc
# starters
L=lines('src/starter_choose.c'); st=[]; on=False
for i,l in enumerate(L,1):
    if 'sStarterMon' in l and '=' in l: on=True; continue
    if on:
        m=re.search(r'SPECIES_(\w+)',l)
        if m: st.append(dict(species=m.group(1),line=i))
        if '};' in l: break
out['starters']=st
# ingame trades
L=lines('src/data/trade.h'); tr=[]; cur=None
start=[i for i,l in enumerate(L) if 'sIngameTrades[]' in l][0]
for i in range(start,len(L)):
    l=L[i]
    m=re.match(r'\s*\[(INGAME_TRADE_\w+)\]',l)
    if m: cur=dict(id=m.group(1),line=i+1); tr.append(cur)
    m=re.search(r'\.species = SPECIES_(\w+)',l)
    if m and cur: cur['species']=m.group(1); cur['species_line']=i+1
    m=re.search(r'\.requestedSpecies = SPECIES_(\w+)',l)
    if m and cur: cur['requested']=m.group(1); cur['req_line']=i+1
    if l.startswith('};'): break
out['trades']=tr
# trade level probe
T=lines('src/trade.c'); out['trade_probe']=[(i+1,l.strip()) for i,l in enumerate(T) if re.search(r'MON_DATA_LEVEL|InGameTradePokemon',l)][:14]
# wild
W=lines('src/data/wild_encounters.json'); wd=[]; group=None; mp=None; bl=None; typ=None; idx=0; mn=mx=None
groups={'old_rod':range(0,2),'good_rod':range(2,5),'super_rod':range(5,10)}
for i,l in enumerate(W,1):
    m=re.search(r'"label":\s*"(\w+)"',l)
    if m and 'base_label' not in l: group=m.group(1); mp=None; bl=None
    m=re.search(r'"map":\s*"(\w+)"',l)
    if m: mp=m.group(1)
    m=re.search(r'"base_label":\s*"(\w+)"',l)
    if m: bl=m.group(1)
    m=re.search(r'"(land_mons|water_mons|rock_smash_mons|fishing_mons)":\s*\{',l)
    if m: typ=m.group(1); idx=0
    m=re.search(r'"min_level":\s*(\d+)',l)
    if m: mn=int(m.group(1))
    m=re.search(r'"max_level":\s*(\d+)',l)
    if m: mx=int(m.group(1))
    m=re.search(r'"species":\s*"SPECIES_(\w+)"',l)
    place = mp if group=='gWildMonHeaders' else bl
    if m and typ and place:
        rod=None
        if typ=='fishing_mons': rod=[k for k,r in groups.items() if idx in r][0]
        wd.append(dict(species=m.group(1),map=place,type=typ,rod=rod,min=mn,max=mx,line=i,group=group)); idx+=1
out['wild']=wd
# special
sp=[]
for f in ['src/roamer.c','src/wild_encounter.c']:
    for i,l in enumerate(lines(f),1):
        m=re.search(r'SPECIES_(\w+)',l)
        if m and m.group(1) not in('NONE','EGG'): sp.append(dict(file=f,line=i,species=m.group(1),text=l.strip()[:110]))
out['special']=sp
# evolutions
L=lines('src/data/pokemon/evolution.h'); ev=[]; cur=None
for i,l in enumerate(L,1):
    m=re.match(r'\s*\[SPECIES_(\w+)\]\s*=',l)
    if m: cur=m.group(1)
    if cur:
        for t in re.finditer(r'\{(EVO_\w+),\s*([^,{}]+),\s*SPECIES_(\w+)\}',l):
            ev.append(dict(frm=cur,method=t.group(1),param=t.group(2).strip(),to=t.group(3),line=i))
out['evo']=ev
# egg groups
L=lines('src/data/pokemon/species_info.h'); eg={}; cur=None
for i,l in enumerate(L,1):
    m=re.match(r'\s*\[SPECIES_(\w+)\]\s*=',l)
    if m: cur=m.group(1)
    m=re.search(r'\.eggGroups\s*=\s*\{\s*(\w+),\s*(\w+)',l)
    if m and cur and not l.rstrip().endswith('\\'): eg[cur]=[m.group(1),m.group(2),i]
out['egg']=eg
# daycare lines
out['files']={f:len(lines(f)) for f in ['src/daycare.c','src/roamer.c']}
print(json.dumps(out,separators=(',',':')))
