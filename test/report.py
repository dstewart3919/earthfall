await ef("__ef.warm.then(()=>1)"); await steps(5); await ef("(__ef.render(),1)"); print('\n'.join('R '+x for x in await ef("__ef.report()")))
