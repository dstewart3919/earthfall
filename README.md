# Space Engine

**Live:** https://dstewart3919.github.io/space-engine/

Take off in the Obsidian Dagger, climb through the clouds into orbit, and go on: to the Moon, the planets, the sun, other
stars, a black hole, out to the whole galaxy. In strike view, break any of it. One simulation at every scale: the planet
you walk away from is the planet that cracks.

## Run it

Serve the folder (`python3 -m http.server`) and open `index.html`. three.js r170 comes from a CDN through the import map.
The page runs the packed code in `pack/`; add `?code=plain` to run `src/` as it is.

## Where things are

| Folder | What is in it |
| --- | --- |
| `src/` | The source: plain ES modules, sorted by what they are about. **[src/README.md](src/README.md) lists every file.** |
| `src/systems/`, `src/engine/predator.js` | The parts of a frame, one file each, in the form of the Predator Engine (fx-lab). **[src/SYSTEMS.md](src/SYSTEMS.md)** lists them, what each needs, its settings, and the order of a frame. |
| `src/engine/budget.js` | How much work a frame may do, and what each kind of job costs. |
| `src/engine/settings.js` | Every switch in one place, with the older looks they bring back. |
| `src/ground/cells.js`, `src/ground/fields.js`, `src/destroy/dirt.js`, `src/destroy/blow.js` | Craters, slides, thrown earth and dust of small craft, from [terrain-destruction-systems](https://github.com/dstewart3919/terrain-destruction-systems), fitted to round worlds. |
| `src/ground/landform.js`, `src/ground/erode.js` | The terrain generator: shore lines, beaches, cliffs, sea floor, dunes, valleys, from the true coast lines (`tools/make_coast.py`); and what running water cuts into a mountain. |
| `src/ground/rivers.js`, `src/ground/river.js` | 1,700 rivers along their true courses, and the water in them, after [river-systems](https://github.com/dstewart3919/river-systems). Made by `tools/make_rivers.py`, then `tools/make_river_levels.mjs`. |
| `src/ground/landlook.js` | What the land is covered with: materials of the [material-manager](https://github.com/dstewart3919/material-manager) (`tools/matkit.py`), woods, bush and fields (`tools/make_cover.py`). |
| `src/ground/surf.js`, `src/ground/swell.js` | The sea from near by: open-sea waves after [sea-state-ocean](https://github.com/dstewart3919/sea-state-ocean), surf, wash and the shallow-water solver from [shoreline-systems](https://github.com/dstewart3919/shoreline-systems). |
| `src/ground/wake.js`, `src/ship/seafx.js`, `src/ship/spume.js`, `src/ship/wade.js`, `src/picture/undersea.js` | What the ship and its weapons do to the sea (the wake of a low, fast pass, blasts on and under the water), diving into it, and the picture down there. After the low jet and the blasts of the Sea State Ocean app. |
| `src/vendor/` | Voronoi fracture and rocks from [rock-smasher](https://github.com/dstewart3919/rock-smasher), unchanged. |
| `pack/` | Made from `src/` by `tools/pack.mjs`. Do not edit. |
| `assets/` | Maps, textures, the ship. |
| `test/` | Scenarios played in headless Chrome. [test/README.md](test/README.md) says what each group is for. |
| `tools/recorder/` | A separate copy of the game that writes down every jolt (`make.sh`). Never part of the game. |
| `tools/` | `pack` (before every release), `tidy` (layout of the code), `map` (writes src/README.md), and the makers of the baked maps. |

## Changing something

1. Edit `src/`.
2. `npm run tidy`, and `npm run map` if you added a file (first line of the file: what it is for).
3. `python3 test/run.py <scenario>` for what you touched.
4. Raise `V` in `sw.js`, then `npm run pack`.

Rules that keep it working:

- The number of lights never changes while it runs, or every shader is built again.
- A world's own numbers go into uniforms, never into shader text, so that worlds of a kind share one shader.
- `resize()` only at the start of a frame, never after `render()`.
- Shader text that is patched goes through `swap()` (engine/world.js), which stops if the patch finds nothing.
- The sun's shape is summed twice, in its shader (`hS`) and in `heightAt`: change both. The same for giants (`gasH`).
- Nothing made in `makeDestroy` may read a world's height map: worlds are prepared before their maps are in.

## Live maps

`src/tiles.js` uses [NASA-AMMOS/3DTilesRendererJS](https://github.com/NASA-AMMOS/3DTilesRendererJS), the three.js
library that streams globe data the way Cesium does, through plugins:

- **No key:** `TerrariumMeshPlugin` (real elevation from the AWS/Mapzen terrain tiles) draped with an
  `XYZTilesOverlay` of Esri World Imagery (satellite) or OpenStreetMap (roads).
- **Google Maps key:** `GoogleCloudAuthPlugin` for Google Photorealistic 3D Tiles, the data Google Earth shows.
  The key needs the Map Tiles API enabled. This path has not been tested (no key was available).

Streaming needs the open internet, so it works on GitHub Pages or a local server but not inside a claude.ai
artifact, which may not fetch from other sites. There the built-in Earth is used.

## Other repos looked at

- [takram-design-engineering/three-geospatial](https://github.com/takram-design-engineering/three-geospatial):
  precomputed atmospheric scattering (`@takram/three-atmosphere`) and volumetric clouds with light shafts
  (`@takram/three-clouds`), built to sit on top of 3DTilesRendererJS. Higher fidelity than the atmosphere and
  clouds here, but heavier and tied to the `postprocessing` library. The natural upgrade path.

## Credits

Earth's land colours: NASA Blue Marble (public domain, via @freetiler/nasa-bluemarble); water mask and clouds: NASA Visible Earth (via turban/webgl-earth);
heights of the land: ITU-R P.1511-2 (1/12 degree, from the PyPI package itur 0.4.0); rivers and coast lines: [Natural Earth](https://www.naturalearthdata.com/) (public domain; the coasts via world-atlas); night lights: NASA Black Marble (via three.js examples). Ship: Obsidian Dagger from rig-motion-lab.
Mercury, Venus, Mars, Jupiter, Saturn and its rings, Uranus, Neptune, Milky Way: colour maps by [Solar System Scope](https://www.solarsystemscope.com/textures/) (CC BY 4.0, from NASA data; toned and
shaded here). Hills on Mercury and Venus are estimated from those maps. Mars heights from NASA's MOLA laser altimeter (via jaanga/mars-heightmaps-128p). Moon: NASA CGI Moon Kit.
