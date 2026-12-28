# Earthfall

**Live:** https://dstewart3919.github.io/earthfall/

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
| `src/engine/settings.js` | Every switch in one place, with the older looks they bring back. |
| `src/vendor/` | Voronoi fracture and rocks from [rock-smasher](https://github.com/dstewart3919/rock-smasher), unchanged. |
| `pack/` | Made from `src/` by `tools/pack.mjs`. Do not edit. |
| `assets/` | Maps, textures, the ship. |
| `test/` | Scenarios played in headless Chrome. [test/README.md](test/README.md) says what each group is for. |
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

Earth imagery, elevation, water mask and clouds: NASA Blue Marble / Visible Earth (via turban/webgl-earth);
night lights: NASA Black Marble (via three.js examples). Ship: Obsidian Dagger from rig-motion-lab.
Mercury, Venus, Mars, Jupiter, Saturn and its rings, Uranus, Neptune, Milky Way: colour maps by [Solar System Scope](https://www.solarsystemscope.com/textures/) (CC BY 4.0, from NASA data; toned and
shaded here). Hills on Mercury and Venus are estimated from those maps. Mars heights from NASA's MOLA laser altimeter (via jaanga/mars-heightmaps-128p). Moon: NASA CGI Moon Kit.
