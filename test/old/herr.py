await steps(3); await ef("(__ef.place(40.7,-74,3000),__ef.Ship.landed=false,1)"); await steps(5)
print(await ef("(()=>{try{__ef.go('jump',__ef.WORLDS[24]);return 'ok'}catch(e){return e.stack.split('\\n').slice(0,6).join(' | ')}})()"))
