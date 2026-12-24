import os
await steps(3); await ef("__ef.setMode('strike')"); await ef("__ef.look(__ef.WORLDS[10])"); await steps(5)
await ef("window.PM=__ef.Star.warmPair(),0")
V=os.environ.get('V','0')
await ef("""(v=>{const m=PM[0].material;let s=m.fragmentShader;const i=s.indexOf('vec3 tint=mix(uStar,uTwo,who);')+30;
if(v=='1'){s=s.slice(0,i)+' gl_FragColor=vec4(n*0.5+0.5,1.0); gl_FragDepth=0.5; }';}
if(v=='2'){s=s.replace('vec3 Pw=O+rd*t;','t=min(t,40.0); vec3 Pw=O+rd*t;');}
if(v=='3'){s=s.replace('for(int i=0;i<64;i++)','for(int i=0;i<8;i++)');}
if(v=='4'){const a=s.indexOf('void main');s=s.slice(0,a)+'void main(){ vec3 rd=normalize(vD); float b=dot(uO,rd), disc=b*b-uC; if(disc<0.0 || b>0.0) discard; float t=uC/(-b+sqrt(disc)); vec3 p=uO+rd*t, n=normalize(p), w=wts(n); float mu=max(dot(n,-rd),0.0); float pale=uPale; vec3 tint=uStar;'+s.slice(i);}
if(v=='5'){s=s.replace('for(int i=0;i<64;i++)','for(int i=0;i<1;i++)').replace(/for\(int i=0;i<4;i\+\+\)\{ vec3 k=.*?n=normalize\(n\);/,'n=normalize(Pw);');}
if(v=='6'){s=s.replace('p=normalize(p)*RM;','p=normalize(p+1e-5)*RM; n=normalize(n+vec3(1e-6)); if(!(dot(n,n)>0.5)) n=vec3(0.0,0.0,1.0);');}
if(v=='7'){s=s.replace('px<0.12 && mu>0.05','px<-1.0');}
if(v=='8'){s=s.replace('float uTone;','float uTone;').replace('gl_FragColor=vec4(col*uGain','if(!(dot(col,col)<1e6)) col=vec3(0.0); gl_FragColor=vec4(col*uGain');}
if(v=='9'){s=s.replace(/for.int i=0;i<4;i[+][+].. vec3 k=.*?n=normalize.n.;/,'n=normalize(Pw);');}
if(v=='10'){s=s.replace('for(int i=0;i<64;i++)','for(int i=0;i<1;i++)');}
if(v=='11'){s=s.replace('if(uSh.w>0.0) s+=','if(false) s+=');}
if(v=='12'){s=s.replace(/bool h1=ball.*?discard; float t=rg.x/,'rg=vec2(2.0,20.0); float t=rg.x');}
const cutAt=(q)=>{const k=s.indexOf(q,i);if(k<0)throw 'no '+q;s=s.slice(0,k)+' gl_FragColor=vec4(fract(p)+n,1.0); gl_FragDepth=0.5; }';};
const OUT={40:['act=min(act,1.4)','vec3(um+pen+act+fil)'],41:['float pulse','A+B+C'],42:['if(low>0.004)','vec3(heat)'],43:['heat=mix(heat,(0.10+0.72','vec3(heat+relief)'],44:['float open=0.0','vec3(heat)'],45:['if(uOld>0.001)','vec3(heat+open)'],46:['vec3 A=tri','vec3(px)+dx+dy+w']};if(OUT[v]){const k=s.indexOf(OUT[v][0],i);s=s.slice(0,k)+' gl_FragColor=vec4('+OUT[v][1]+',1.0); gl_FragDepth=0.5; }';}
const j0=s.indexOf('float um=0.0',i);const pre=s.slice(0,j0);let post=s.slice(j0);
if(v=='50')post=post.replace(/for.int i=0;i<16;i[+][+]./,'for(int i=0;i<1;i++)');
if(v=='51')post=post.replace(/for.int i=0;i<16;i[+][+].[^]*?act=min/,'act=min');
if(v=='52')post=post.replace('textureLod(tS,vec2(an*9.0','textureLod(tS,0.0*vec2(an*9.0').replace(',L).r',',0.0).r').replace(',L).g',',0.0).g');
if(v>='50'&&v<'60'){s=pre+post;}
if(v=='20')cutAt('act=min(act,1.4)');if(v=='21')cutAt('float pulse');if(v=='22')cutAt('if(low>0.004)');if(v=='23')cutAt('heat=mix(heat,(0.10+0.72');if(v=='24')cutAt('float open=0.0');if(v=='25')cutAt('if(uOld>0.001)');
if(v=='30'){s=s.replace(/. float hot=join.*?smoothstep.0.35,0.7,B.g..; ./,'');}
if(v=='31')cutAt('col*=mix(vec3(1.0),vec3(1.05');if(v=='32')cutAt('gl_FragColor=vec4(col*uGain');if(v=='33'){s=s.replace('gl_FragDepth=zlog(t*1000.0*uQ*dot(rd,uFw))','gl_FragDepth=0.5');}
m.fragmentShader=s;PM.forEach((m,j)=>m.visible=j==0)})('"""+V+"""')""")
for i in range(3): await ef("__ef.render()"); await pg.wait_for_timeout(500)
print('V',V, await ef("document.querySelector('canvas').getContext('webgl2').isContextLost()"))
