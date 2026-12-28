import json, os
await ef("__ef.warm.then(()=>1)")
names=await ef("""(()=>{const out={};for(const i of [0,1,2,3,4,5,6,7,8,10,12]){const w=__ef.WORLDS[i];try{if(!w.ground)w.prime();}catch(e){out[w.name]='ERR '+e;continue}const g=w.ground;if(!g.material){out[w.name]="no material: "+Object.keys(g).join(",").slice(0,300);continue}out[w.name]={f:g.material.fragmentShader,v:g.material.vertexShader,qf:g.quick.fragmentShader,qv:g.quick.vertexShader,d:JSON.stringify(g.material.defines||{}),qd:JSON.stringify(g.quick.defines||{})}}return JSON.stringify(out)})()""")
D=json.loads(names); json.dump(D,open('/tmp/shaders.json','w'))
import difflib
ks=[k for k in D if isinstance(D[k],dict)]
print({k:(len(D[k]['f']),len(D[k]['v']),len(D[k]['qf']),D[k]['d'],D[k]['qd']) for k in ks}); print([ (k,D[k]) for k in D if not isinstance(D[k],dict)])
def diff(a,b,part):
    A=D[a][part].split('\n'); Bb=D[b][part].split('\n'); n=0
    for l in difflib.unified_diff(A,Bb,lineterm='',n=0):
        if l.startswith(('---','+++','@@')): continue
        n+=1
        if n<=int(os.environ.get('NL','14')): print('   ',l[:260])
    print(f'  [{a} vs {b} {part}: {n} differing lines]')
for a,b in [('mars','mercury'),('mars','venus'),('mars','moon'),('jupiter','saturn'),('mars','earth'),('jupiter','uranus')]:
    if a in ks and b in ks: diff(a,b,'f'); diff(a,b,'v')
