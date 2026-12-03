# Keep Looking

I visualize 59,962 synthetic particles on a radar screen as an aggregate-based artistic reconstruction of UFO sighting statistics attributed to the National UFO Reporting Center (NUFORC). The sweep rotates continuously, illuminating particles and then letting them fade, the same way a real radar trace decays.

## What it does

Each dot is a synthetic particle, not an individual report. The included particles span 1905–2023. Distance from the center encodes year on a 1940–2024 scale: years before 1940 are clamped to the center, while newer years sit farther out. The rotating sweep line hits each point and briefly lights it up. Hover to see its invented date and time and independently sampled location, shape, size, and speed category.

The encoding is literal: the visualization works like a radar because the subject matter is the kind of thing you'd see on a radar.

- **Shape** is encoded as a glyph at high zoom (light, disk, triangle, fireball, sphere, circle, other)
- **Speed category** affects animation behavior: Instant and Short particles jitter, Medium particles pulse, and Long particles orbit slightly. These are category labels, not measured velocities.
- **Size** controls dot radius (small/medium/large)
- Zoom in up to 10x to pick apart dense clusters; drag to pan

## Controls

| Input | Action |
|-------|--------|
| Mouse move | Highlight nearest particle |
| Scroll wheel | Zoom in/out (0.8x–10x) |
| Click + drag | Pan |
| Pinch | Zoom (mobile) |
| Touch + drag | Pan (mobile) |
| Tap | Toggle UI lock |

## Stack

- D3.js v7 for data loading and layout math
- Canvas API for the radar rendering loop
- Inter + JetBrains Mono for the monospace readout aesthetic
- No frameworks, no build step

## Files

```
keep-looking/
├── index.html                  # Full radar visualization
├── data/
│   └── watchers_data.json      # 59,962 synthetic particles
├── process_watchers_data.py    # Aggregate-based particle generator
└── card.png                    # 1024x628 Open Graph image
```

## Data

Attribution: [National UFO Reporting Center (NUFORC)](https://nuforc.org/).

`process_watchers_data.py` uses yearly counts to allocate particles, scaling toward 60,000 when the total exceeds that number. It truncates each scaled yearly count and keeps at least one particle for each nonzero year, so the result is approximate. It independently samples shape, size, speed category, and state from their aggregate distributions. This loses relationships between those attributes. Dates and times are invented: months, days within each month, hours, and minutes are sampled uniformly, with February capped at 28 days. No witness descriptions are included.

The five aggregate inputs are absent from this repository. The exact source export, acquisition method, retrieval date, and applicable redistribution terms are undocumented. I cannot establish those details from the included particle JSON. The existing NUFORC attribution identifies the claimed source, but does not establish permission to redistribute the aggregates or derived data.

### Generating particles

The generator uses only the Python standard library. To generate a repeatable output, supply authorized copies of these JSON arrays in `data/aggregates/` (or a directory passed with `--input-dir`):

| File | Fields in each object |
|------|-----------------------|
| `ufo_by_year.json` | `year` (integer), `count` (nonnegative integer) |
| `ufo_shapes.json` | `Shape` (string), `count` (nonnegative integer) |
| `ufo_size_state.json` | `size` (string), `count` (nonnegative integer) |
| `ufo_speed_state.json` | `speed` (string), `count` (nonnegative integer) |
| `ufo_by_state.json` | `state` (two-character code), `count` (nonnegative integer) |

Each attribute distribution needs a positive total count. Run from the repository root:

```bash
python3 process_watchers_data.py --help
python3 process_watchers_data.py --input-dir data/aggregates --output data/watchers_data.json --seed 0
```

The default paths are relative to the script's directory; explicit relative paths resolve from the working directory. The seed defaults to `0`. Identical ordered inputs and the same seed produce repeatable output in the same Python environment. The original inputs and seed are unavailable, so this command cannot reproduce the checked-in JSON exactly. The browser also randomizes particle angles and animation on each load.

## Running locally

```bash
python3 -m http.server 8000
# open http://localhost:8000
```

No build step is required. D3.js and Google Fonts load from external services, so the page needs network access for D3 unless it is already cached. The included JSON is sufficient to view the artwork; regeneration requires the missing aggregate inputs.

Part of the [data poems collection](https://dr.eamer.dev/datavis/poems/) at dr.eamer.dev.

## License

The project code is licensed under [MIT](LICENSE). Data provenance and redistribution terms remain unresolved and are separate from the code license. D3.js and Google Fonts are third-party resources loaded externally and retain their own licenses; no copies are vendored here.
