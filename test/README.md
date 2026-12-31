# Tests

Each file is a scenario: a few lines of Python that drive the real game in headless Chrome and print what they find, or
take pictures into `shots/`.

    python3 test/run.py fluid            # by name; add a width and height for another screen: ... fluid 900 500
    PACK=1 python3 test/run.py fluid     # the packed code instead of src/
    SEED=7 ...                           # the same random numbers every time
    LOOP=1 ...                           # the real frame loop instead of stepping by hand
    QS='?date=2027-08-02' ...            # something in the address
    LIVE=1 ...                           # let the page reach the map servers

One at a time: they share a port. In a scenario: `steps(n, dt)`, `shot(name)`, `ef(js)`; `window.__ef` is everything the
game shows to tests (src/game/hooks.js). `_qa.py` has helpers for taps, holds and fixed camera views.
After touching the sun's shape run `fluid` as well as `sunend`: the first uses `heightAt`, the second does not.
To compare two versions: `same` (pictures) and `shaders` (every shader, spaces aside).

## Quick checks

Does it start, and do the parts hang together.

`first`, `comments`, `off`, `keys`, `ui`, `ui3`, `buttons`, `loop`, `flicker`, `maps`, `shaders`

## Flying

Take-off, handling, landing, re-entry, sound barrier, cockpit, the ship's own effects.

`fly`, `feelfly`, `landings`, `entry`, `skip`, `mach`, `bar`, `cone`, `booms`, `cockpit`, `shed`, `feel`, `jit`, `ways`, `way3`, `voyage`, `loop`, `dive`

## Jumps and the map

Jumping, arriving, the star map, the zoom out.

`jump`, `jump2`, `jump3`, `jump4`, `jump5`, `realjump`, `plot`, `plot2`, `lag`, `deepjump`, `gal`, `gal2`, `gal3`, `gal4`, `zoom`, `zoom2`, `sysview`, `sysclose`, `exotap`, `mapcost`

## The sun

Its surface, hits on it, its death, diving in.

`sun`, `sun2`, `sun3`, `sunlow`, `alive`, `glare`, `flare`, `shafts`, `fluid`, `fluid2`, `feed`, `front`, `die`, `die2`, `sundie`, `sundie2`, `sunend`, `endcost`, `duo`, `duo2`, `duo3`, `sundive`, `sunhand`, `suncross`

## Breaking worlds

Every weapon, cracks, the burst, the wreck.

`arsenal`, `beams2`, `noflash`, `beamcost`, `strikemisc`, `sweep`, `s1`, `slice`, `slice2`, `slice3`, `slice4`, `slice5`, `tap`, `collide`, `ruin`, `ruin2`, `peel`, `anti`, `vac`, `doom`, `caught`, `white`, `cracks`, `pieces`, `wreck`, `ej`, `ej2`, `gasfx`, `heat`, `heat2`, `flash`, `rem`, `misc51`, `c51`

## Worlds and weather

The planets, time, eclipses, storms, rings, the belt, the comet.

`planets`, `mars`, `system`, `sol`, `time`, `ecl`, `moonview`, `terra`, `terra2`, `clouds`, `skies`, `heavens`, `glow`, `weather`, `ringjump`, `belt`, `belt2`, `cm`, `comet`, `comet2`, `dive2`, `wx`, `fields`, `kinds`, `kinds2`, `sh1`, `sh2`, `cloudsame`

## Deep space

Gas, the pulsar, the black hole, the edge.

`nebula`, `neb2`, `dp`, `dp2`, `puls`, `edge`, `hole`, `hole2`, `holesame`, `fall`

## Speed

How long frames take, what stalls, which shaders are built when. Only relative: there is no graphics chip here.

`perf`, `cost`, `cost2`, `cost47`, `where5`, `groundcost`, `aircost`, `cloudcost`, `cloudparts`, `holecost`, `hitch2`, `hitch3`, `prime`, `newprog`, `progs`, `progm`, `prof`, `shdiff`, `same`, `real2`, `airhit`, `airway`, `waste`, `vertcost`, `groundcut`, `firsthit`, `enginecost`

The whole trip: `tour` (OUT=name BENCH=1 SEED=7) flies low over every world, climbs out, goes round to the night side, jumps, visits the sun and the
deep places; it times every function and draw and saves a picture at each stop. `python3 test/delta.py before after` then prints what got faster or slower and
how many pixels changed. Both runs must visit the same worlds in the same order. `parts` (V="0:0.25,10:3000", world:km): what each material costs there.
`patches`: how many of the ground's patches that are drawn reach the screen. With SEED set the date is fixed too, so the sun stands where it stood.

The same picture? `same` and `samedeep` (24 ground views; every world, deep place and strike view) save pictures to compare two
builds; `slim` compares the short and the full ground shader in one run; `shipsame` with SW="ship=full" the two ship files.
SW="name=value" sets a switch (src/engine/settings.js) for any test.

## Other


`mats` (the ground close up on every world; SW="mats=old" for before), `icy` (frozen ground), `burnseq` (the engines through a flight), `burnfilm` (at each throttle from the side), `sound`, `poster`, `live`

## old/

One-off scripts from along the way. They still run by name, but most were written for one question.

## Benchmark: a timer in every function
The build puts the timers in; `src/` and the game that is played (`pack/`) never hold any.

    BENCH=1 ESBUILD=... ACORN=... node tools/pack.mjs          the same game with timers, into bench/ (tools/timers.mjs)
    BENCH=1 SEED=7 OUT=before python3 -u test/run.py bench     loading and nine scenes; saves shots/bench_before.json
    BENCH=1 SEED=7 VS=before python3 -u test/run.py bench      after a change: each line beside what it was

ONLY=orbit,sun picks scenes, N frames each, TOP lines a list. Own: the function by itself; whole: with all it called.
Any other test runs on the timed build too with BENCH=1; `__T.begin()` and `__T.end()` in the page read the timers.
- `passab` two versions of a screen pass (air, final picture, glow) timed in turns in the same page, and their pictures compared. Trust this over two separate runs: the machine changes speed between runs.
- `matab` the same for a change of text in the worlds' materials.
- `shipparts` what each part of the ship costs. `shipab` the hull as it was (both sides) against as it is.
- `shipback` finds the hull faces seen from behind (writes shots/backs.json; for a new ship copy it to tools/dagger_backs.json and run tools/dagger.mjs again).
- `dagger` the ship from six sides. `shipcost` what it costs a frame (SW="ship=first" for the Dagger of v99).
- `countdown` the clock before a jump, what it showed against how long was really left (TO = world number).
- `blaster` the ship's blasters on each kind of target (S = low, sea, orbit, moon, rock, ice, sun, jup, gone, strafe, fps). `blastbtn` the button by touch with the stick held, the cockpit, the E key, Rebuild, a jump.
- The offline worker is blocked in tests (it fetched past the local copy of three.js); OFFLINE=1 or the test `off` lets it run.
