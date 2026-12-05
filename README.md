# Strategic Group Finder

Finds strategic groups among 16 US live-sports properties from sourced attributes, instead of asserting two axes. PCA picks the map axes; k-means (checked against Ward clustering) picks the groups.

**Live tool:** https://mwhiz27.github.io/competitor-map/

- `data/properties.json` — 16 properties x 9 attributes; each cell is `[value, source id, estimate flag, note]`.
- `data/sources.json` — citations.
- `template.html` — the page; all math (Jacobi PCA, k-means++, Ward, silhouette, ARI, leave-one-attribute-out) runs in the browser. `#k=3` in the URL fixes k.
- `build.py` — validates the data and writes `dist/index.html`. No dependencies.

To republish: `python3 build.py`, copy `dist/index.html` to the `gh-pages` branch as `index.html`, commit, push.
