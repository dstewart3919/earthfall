exec(open('test/_qa.py').read(),globals().update(pg=pg,steps=steps,shot=shot,ef=ef) or globals())
await strike(); await view('over',5,-150); await pick('asteroid'); await tap(); await run(17); await view('near',5,-150,'g3'); await view('close',5,-150,'g4')
