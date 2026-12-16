import hashlib, difflib, json, sys
def wrap(p):
    b=open(p,encoding='utf-8').read().replace('\r\n','\n'); return '<!-- wp:html -->\n'+b.rstrip('\n')+'\n<!-- /wp:html -->'
H=lambda s: hashlib.sha256(s.encode()).hexdigest()[:16]
out={}
for n,pid in [('homepage',2088),('book',2116),('privacy',2156),('work',2214)]:
    old=wrap(f'out/phoenix-{n}-wordpress-block.html'); new=wrap(f'out/wordpress/phoenix-{n}-block.html')
    if old==new: continue
    a=old.splitlines(keepends=True); b=new.splitlines(keepends=True); ops=[]
    for tag,i1,i2,j1,j2 in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
        if tag=='equal': continue
        start=sum(len(x) for x in a[:i1])
        ops.append((start,start+len(''.join(a[i1:i2])),''.join(b[j1:j2])))
    # apply from the end, choosing small unique anchors
    res=[]; s=old
    for st,en,rep in reversed(ops):
        k=24
        while True:
            lo=max(0,st-k); hi=min(len(s),en+k); x=s[lo:hi]
            if s.count(x)==1: break
            k+=12
        y=s[lo:st]+rep+s[en:hi]; res.append([x,y]); s=s[:lo]+y+s[hi:]
    assert s==new, n
    # verify forward application in this order
    t=old
    for x,y in res:
        assert t.count(x)==1; t=t.replace(x,y)
    assert t==new
    out[pid]={'name':n,'before':H(old),'after':H(new),'ops':res}
    print(n,pid,H(old),'->',H(new),'ops',len(res),'chars',sum(len(x)+len(y) for x,y in res))
json.dump(out,open('/tmp/push_ops.json','w'))
