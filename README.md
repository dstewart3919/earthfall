# Earthfall

**Live:** https://dstewart3919.github.io/earthfall/

Hosting: GitHub Pages from `main` / root. The empty `.nojekyll` makes Pages serve the files as-is. All asset paths are relative, so it works under `/earthfall/`.


Take off in the Obsidian Dagger, climb through the clouds into orbit, visit the sun, fly back and land.
Switch to destroy mode and blow the Earth up. A companion to Worldshatter.

Plain ES modules, no build step. three.js r170 loads from a CDN through the import map in `index.html`.
Serve the folder (`python3 -m http.server`) and open `index.html`.

## What is in it

| File | What it does |
| --- | --- |
| `src/world.js` | Units (km), constants, shared state. Everything is drawn relative to the camera so it stays precise from the ground to the sun. |
| `src/earth.js` | The planet: a cube-sphere quadtree of terrain patches that refines down to 10 m cells. Heights from a NASA elevation map plus ridged fractal detail; colour from NASA Blue Marble; close-up ground materials from the parallax texture tool. Also the scar map and the crack shader used when the planet is destroyed. |
| `src/post.js` | Atmosphere (Rayleigh + Mie single scattering, depth-aware) and a marched cloud layer in one pass; bloom; volumetric light rays; lens flare; tone mapping. |
| `src/light.js` | How much sunlight reaches a place: eclipse shadows, the colour of a dying sun, the dark after it. |
| `src/clock.js` | Time: speeds, next eclipse, sunrise, noon, midnight. Turns the sky, moves the Moon. |
| `src/terra.js` | Terraforming: air, clouds, sea, ice and life on any rocky world. |
| `src/star.js` | Weapons on the sun, and its death. |
| `src/nebula.js` | Gas drawn as a volume: the nebula, and the sun's wreck. |
| `src/sun.js` | The sun at its true size: each pixel finds the ball by itself. Granules with marched depth, threads, sunspots, jets, corona, loops and flares. Nothing scrolls; patterns baked by `tools/make_sun.py` dissolve from one placement to the next. |
| `src/ship.js` | The Obsidian Dagger (model from rig-motion-lab), flight model, launch / return / land autopilots, chase camera, engine and re-entry glow. |
| `src/deform.js` | The one record of what has been done to the ground: analytic craters and bores. The terrain, the ship's collision and the shader all read it, so damage is the same from orbit and from the surface. |
| `src/destroy.js` | Weapons (meteor, asteroid, laser, planet cracker) acting on that record, the strike (orbit) camera, and the end: cracks, a fireball blast and rock-smasher shards. |
| `src/vendor/rock-smasher/` | Voronoi fracture from github.com/dstewart3919/rock-smasher, unmodified. |
| `src/tiles.js` | Live map streaming (see below). |
| `test/` | Headless-Chrome scenarios: `python3 test/run.py test/final.py`. `LIVE=1` lets the page reach the map servers. |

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
