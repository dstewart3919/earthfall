await steps(3); await ef('__ef.settle()'); await steps(2,0.05); await shot('q0'); print(await ef('JSON.stringify(__ef.info())'))
