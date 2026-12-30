# Code-Ara "Cloud Circuit" — handoff for another AI

Owner: studio owner of **Code-Ara (کدآرا)**, a Persian (RTL) web-development studio. Communicates in English (often voice-dictated, so wording can be odd: "peel" = pill, "swel" = swell) and Persian. Customers are waiting; they asked for fast iterations. They send screenshots/videos for every task and want a **slider/tweak panel for everything** so they can fine-tune by eye.

Live artifact (Claude Design): https://claude.ai/artifact/D6DatQh1w4qL8FtyrrQwDd  — two pages: **Website** (`Main.dc.html`, 1440x700) and **Circuit Lab** (`Circuit.dc.html`, 1440x810).

## 0. What is in this package
```
project/Circuit.dc.html   the 3D circuit-on-a-cloud component (WebGL) + lab UI + settings panel   <- the heart of the project
project/Main.dc.html      the Persian landing page; embeds Circuit as its background; glass-frame CSS + glass settings panel
project/canvas.json       Claude Design canvas index (pages/artboards)
standalone/circuit-viewer.html   runs Circuit with NO Claude Design runtime (any browser with WebGL2). Same component code, tiny shim.
reference/CODE-ara_svg.svg       the logo (single path, Figma angular gradient violet #6600ff -> magenta #ff00cc -> cyan #00fff6)
reference/frames/*        frames pulled from the owner's reference recordings (see index in 6.)
reference/tools/*         fit_camera.py (photogrammetry), render_check.py (headless screenshot of the standalone viewer)
../original-uploads/   every original screenshot/recording the owner uploaded (85 MB, same zip as this folder)
```
`*.dc.html` is Claude Design's format (`<x-dc>` markup with `{{ holes }}`, `<sc-for>`, `<sc-if>`, `<dc-import>`, and a `class Component extends DCLogic` script). It only runs inside Claude Design. The rendering code inside `Circuit.dc.html` (`scene()`) is plain JS/WebGL and framework-independent; `standalone/circuit-viewer.html` proves it. To port to React/Vue/etc: keep `scene()`, `ROWS/DEF/cfg`, and provide a `<canvas>`, a labels container (9 `.cl` pills + SVG sprite `#i0..#i11`) and pointer/wheel/key handlers (see the bottom of the standalone file for the wiring).

## 1. The product idea (owner's words, condensed)
A mini game: the **CPU is the brain of the Code-Ara team**. Famous coding/AI things (Next.js, TypeScript, کدآرا, React, Vue, CSS, GraphQL, Git, Docker, Node.js, Python, Tailwind) travel through the wires toward the CPU as **swells** (the wire gets swollen/puffed up around the word). A **glass pill with the logo + name sits above each swell**. When a swell enters the CPU the CPU **lights up realistically**. Everything sits on a fluffy **cloud**. It is a *recreation of a "lost version"* the owner built over many hours; they want it "exactly like" that version (they only have screenshots/recordings of it).

Owner's explicit requirements so far:
- Wires: not flat pale purple. Profile (top-down) = hot-pink rim | very dark navy band | thin white line | bright orchid body | mirrored. Not too close to each other. Swell = **round, oversized, not flattened**, ~2x wire width. Words travel at ~1 unit/s toward the CPU.
- Pills: **liquid glass, no white fill**, Figma-style border reflections kept; positioned **above** the swell (not on it). Website glass frames: **frost but still no white fill**, plus a tweak panel. Owner's saved glass values: `{"gb":14,"gs":1.25,"gf":0,"gbd":0.45,"gh":1,"gbw":1.25,"gin":0.5,"gsh":0,"gr":24}` (+ they asked for an **edge size** setting, implemented as `gez`, default 10px).
- CPU: silver, semi-bright body with moving rim-light reflections; ultra-glossy black chip on top; the **logo (from the SVG) is a window cut into the chip**; inside it **three thick glowing "liquids"** (violet/magenta/cyan), soft-but-visible borders, not mixing. Light-up on swell arrival must look like a *real light source* (see reference/frames/cpu_burst_*.png), not graphics drawn over the chip.
- Cables must **emerge from inside the cloud**: far ends covered by a couple of cloud bumps (no cut wire lying on the cloud).
- Cloud: first "only under the circuit, remove excess", then (latest) "your cloud is a mini version of the video's — catch up with it, without exceeding" (the video = `Screen_Recording_2026-10-08_223233.mp4`: huge thick overlapping domes, crisp seams, grey-lavender, lit from above). **These two asks conflict — confirm the desired size with the owner.** No crater/"shooting star" dent around cables.
- Settings panels for cloud softness/bump/lighting/under-cable behaviour, wires, CPU, pills, website glass.
- Light: from above (high, slightly left), colors in section 4.

## 2. Circuit.dc.html — how it works
**Props:** `site` (bool: website background mode, transparent bg, camera driven by scroll), `progress` (function -> 0..1 scroll). Lab mode = full UI: orbit/zoom/WASD, presets (still/spin/fast, low/graze/3-4/under, no words) and the settings panel (`ROWS`, generated sliders; geometry sliders rebuild the cloud 300 ms after the last change ~1 s).
**State/cfg:** `cfg` (live values) / `DEF` defaults. Current defaults:
`{ puff: 1, bump: 1, soft: .16, margin: 1.3, thick: 1, seed: 5, uLevel: .2, uWidth: 2.4, uWall: .9, uSoft: .3, az: 200, el: 74, lit: .915, sh: .11, tint: .5, ao: .35, ct: .2, wr: .16, wb: .19, wl: .95, ws: 1.1, liq: 1, refl: 1, lqk: 12, lqg: .8, bst: .8, btd: 1.1, bry: 1, pb: 6, pf: 0, pbd: .4, ph: .9 }`
Keys: puff/bump/soft/margin/thick/seed (cloud shape, rebuild), uLevel/uWidth/uWall/uSoft (cloud under wires, rebuild), az/el/lit/sh/tint/ao/ct (lighting, realtime), wr/wb/wl/ws (wire radius, swell size, swell half-length, word speed), liq/refl/lqk/lqg/bst/btd/bry (CPU liquid, reflections, liquid border sharpness, logo glow, burst strength/fade/rays), pb/pf/pbd/ph (glass pills).
**Coordinates:** y up; CPU centred at origin, top at y~0.64 (4x4 rounded slab, die top y~0.865, die half-size 1.12); wire centre-line y=0.16, radius `wr`. **Three sides carry 3 wires each: +x, -x, +z. The -z side is open (no wires).** Camera: `eye = target + dist*(cos p sin yaw, sin p, cos p cos yaw)`; lab half-FOV 0.271 rad (31 deg), site 0.349 (or `props.fov`). Site keyframes `keys` (yaw starts at pi, top-down, CPU on the left, so the open side faces the bottom of the hero).
**Wire routes** (x,z pairs; first point at the CPU edge; each hook = out, 45-deg jog, lateral run, out again), recovered by photogrammetry from the owner's screenshots:
```
    2,-1.4 5.9,-1.4 6.1,-5.1 11.6,-5.3
    2,0 10.1,0 10.7,-.5 11.7,-.6
    2,1.4 7.8,1.4 7.8,3.9 11.4,4.2
    -2,-1.4 -5.8,-1.4 -6.2,-4.9 -11,-5.1
    -2,0 -9.6,0 -9.8,-.7 -11.2,-.6
    -2,1.4 -7.2,1.4 -7.6,4 -10.5,3.8
    -1.4,2 -1.4,5 -6.5,4.7 -6.4,9.3
    0,2 0,6.8 -.3,7.5 -.9,9
    1.4,2 1.4,5.8 5.6,5.8 5.3,9.7
```
**Renderer** (one WebGL program, GLSL ES 1.00, WebGL2 context if available; Uint32 indices; material switch uniform `k`):
- k=0 **cloud**: iso-surface (surface nets) of a smooth-union SDF of spheres (`ball`, exp-blend, `soft`), grid 165x40x147 @0.22; puffs are placed by distance-to-wires (`fill`), plus 3 bump-puffs over every wire end (`c.end`) so wires emerge from the cloud; a carve ramp (`uLevel + uWall*smoothstep(.1,uWidth,dist)`, smooth-max `uSoft`) keeps a gentle bed under wires; boundary cells are forced outside so extreme sliders still give a closed mesh. Vertex = pos, normal, (open, wireDist) for lighting; lighting is per-pixel in the shader (light az/el, lit/shadow/deep colors, AO, contact).
- k=1 **wires**: tube meshes; the vertex normal's *length encodes arc-length* (`length(n)-1`), and the vertex shader applies the swell at runtime from uniforms `w=(wordPos,len)`, `uB=(radius,swell,halfLen)` (round swell, lifted). Shading = **reflection of a fake environment by `reflect(-v,n).y`** (body >0.28, white line 0.22, navy band down to -0.55, pink below -0.8) which reproduces the owner's top-down profile at any angle.
- k=2 CPU body (env reflections, fresnel rim, pink/white side accents), k=4 die body (glossy black), k=3 die top: logo mask texture (SVG path via `Path2D`, 1024px) -> three moving colour sources (`liqAt`, soft Voronoi) lit through the mask, mip-bias glow, black centre disc during burst, and `beam()` = light leaking out of the logo lines (marches the mask outward) for the **burst**; the burst also tints the chip top near the die.
- Labels = HTML pills positioned by projecting the swell centre; occluded behind the CPU -> 15% opacity. Each cable has its own word list (`WORDS`), changes when the swell wraps. `burst` jumps +0.85 whenever a swell reaches the CPU and decays with `btd`.
- Fonts: Vazirmatn (pills, site), JetBrains Mono (UI). Logos in pills are simplified inline SVG symbols (`#i0..#i11`) drawn by us — replace with official artwork if the owner supplies it.

## 3. Main.dc.html (website)
Persian RTL landing page: nav, hero (rotating headline word), services (4 cards), swell/cable band SVGs, "why AI" stats, quote, process (4 steps), CTA, footer. The 3D background is `<dc-import name="Circuit" site=... progress=...>` behind a scroll container; `progress` = scrollTop/(scrollHeight-clientHeight). `.glass` frames use CSS variables set on the root from the glass panel: `--gb` blur, `--gs` saturation, `--gf` white fill, `--gbd` border brightness, `--gh` edge reflection (gradient border via `::before` mask), `--gbw` border width, `--gin` inner glow, `--gsh` shadow, `--gr` radius, `--gez` edge size (inset glow width). Cloud-shaped buttons (`.cloud`) are pure CSS (pseudo-element bumps + drop-shadow).

## 4. Findings from the reference material (so you do not need to redo them)
- **Camera/layout fits** (reference/tools/fit_camera.py): lab "reference view" = `yaw 2.224, pitch .484, dist 27.47, target (.71, 3.57), half-FOV .271` (rms ~2 px on chip+die corners; this is the default lab `goal` and the "3/4" preset). A second fit from a top-down frame of the 22:32 recording gave `yaw 2.774, pitch 1.242, dist 26.25, target (-2.497,-.004), half-FOV .2337` and the same wire layout -> the layout above is reliable. Wire plane assumed y=0.16.
- **Lighting:** overhead light (~74 deg elevation, slightly from the left = defaults az 200/el 74); shading does not rotate with the orbiting camera. **Cloud colors:** lit (231,231,240), mid shadow (207,205,218), deepest underside (180,179,196); page bg (245,246,252) is *brighter* than the cloud. **Wire colors:** body (200,105,230), edge plum (74,38,108)/(46,8,55), underside hot magenta (200,15,145), highlight (234,182,243). **CPU:** top flat mid-silver (135,133,148), side accents pink (250,186,240)/white, die (10,3,15).
- **Liquid motion** (recording 2026-10-10): three coloured sources orbit near the logo centre; each logo pixel takes a soft partition of them -> angular colour sectors that rotate slowly. The white frame/orange hexagon/3 dots in that recording are debug overlays (ignore).
- **Burst** (recording 20261220): calm logo -> frame where the centre ring becomes a solid black disc, soft rays fan out in the liquid colours, logo lines blur and glow, faint glow spills past the die onto the body, then ~1-2 s decay.
- The cloud in the 22:32 recording: much larger/thicker than ours, round overlapping domes, crisp soft seams, shadow mainly on undersides and flanks, wires lie almost flush on it (no canal).

## 5. Status
Done: wires (profile, round swells, flowing words), glass pills (above swells), cloud-only-near-circuit with wire-end bumps, settings panels (lab + website glass), SVG logo + moving liquid, light-up burst (re-done as real light from the logo; compare with `reference/frames/cpu_burst_*`), lighting/color defaults from the video, standalone viewer.
Unverified / known gaps: (1) pills-above-swells and the burst rework were last checked only in headless renders (not by the owner); (2) cloud is still the "mini version" (see 1) and its surface (domes + crisp seams) is not yet like the video; (3) glass is blur + gradient border only — no refraction/distortion ("liquid glass" in the Apple sense); (4) lab tools from the original not rebuilt: creases 25/40/55, patch sliders, erase/add sculpt, "Chip press"; (5) website hero camera keyframes were never re-fitted to the lost hero screenshot (`reference/frames/lost_version_hero.jpg`); (6) mobile/RTL polish; (7) pill logos are our own simplified drawings.

## 6. Reference index (`reference/frames`, originals in `original-uploads/`)
`cloud_topdown/elevated/lowangle.png` (22:32 recording: layout, cloud, light), `cpu_liquid_colors.png` (2026-10-10 recording), `cpu_burst_start/peak.png` (20261220 recording), `lost_version_hero.jpg` + `lost_version_cpu_closeup.png` (the lost website: wire reflection, swell size, glass pills, hero card). Original filenames: `Screen_Recording_2026-10-16_204539*` = lost website walkthrough; `..._2026-10-08_225504_*snapshot*` = lost "Circuit Lab v6" screenshots; `..._2026-10-08_223233*` = lab orbit video (cloud/light); `..._2026-10-10_001455` = CPU liquid; `20261220-0749-11_*` = swell entering CPU; numbered `*_image.png` = screenshots of our build (bug reports).

## 7. Practical notes / pitfalls
- Test headless: `python reference/tools/render_check.py out.png "goal=2.224,.484,27.47,.71,3.57&ui=0"` (Chromium + SwiftShader). Query options: `goal=yaw,pit,dist,tx,tz`, `fov`, `cfg={json}`, `burst=1`, `site=1&p=.3`, `ui=0`.
- GLSL gotchas hit before: a uniform used in both stages needs the same precision (`mediump` in the vertex stage); `smoothstep` with reversed edges works but is technically undefined; avoid `exp` underflow in mediump (soft-min weights are normalised against the nearest source); cloud grid must contain the whole volume (closed by forcing boundary cells outside).
- Claude Design quirks: page saves re-serialize HTML (e.g. `readonly=""`), so publishes can conflict — re-read, merge, republish. Never build UI from script there; use `{{ }}` holes and `<sc-for list=... as=...>`.
- Owner's wording hints: "swel/swell" = the round bulge; "pill/peel" = glass label; "dense/depth of dense" = crater/trench shading around wires or crease depth; "exist from" = "exit from".

## 8. Suggested next steps
1. Ask the owner how big the cloud should be (circuit-hugging vs the video's huge cloud), then build the bigger/thicker dome surface (target: reference/frames/cloud_*.png) — expose dome size/seam sharpness sliders.
2. Have the owner confirm pills-above-swells, burst realism and the wire shading in the live artifact; collect their slider values (`YOUR VALUES` boxes) and bake them in as defaults.
3. Re-fit the website hero camera to `lost_version_hero.jpg`, then check mobile.
4. Optional: real glass refraction, original-lab sculpt/crease tools, official logos.
