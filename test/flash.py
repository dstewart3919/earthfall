await steps(3); await ef('__ef.warm.then(()=>1)'); await ef("__ef.WORLDS[1].raise()"); await ef("__ef.place(30,-60,300);__ef.go('jump',__ef.WORLDS[1])")
Q="(()=>{__ef.render();const c=document.getElementById('c'),t=document.createElement('canvas');t.width=t.height=16;const x=t.getContext('2d');x.drawImage(c,0,0,16,16);const d=x.getImageData(0,0,16,16).data;let s=0,m=0;for(let i=0;i<1024;i+=4){const l=(d[i]+d[i+1]+d[i+2])/765;s+=l;if(l>.9)m++}return [s/256,m/256]})()"
L=[]
for i in range(150):
    await steps(1,1/12); L.append(await ef(Q)); 
    if i%12==0: await pg.wait_for_timeout(100)
print('mean', ' '.join('%.2f'%a[0] for a in L)); print('worst white share',max(a[1] for a in L)); print(await ef("[__ef.Ship.at.name,__ef.Jump.phase]"))
