# portfolio

Source of https://peiyu-xie.github.io/portfolio/, a page for each of my digital design projects.

Plain HTML, CSS and JavaScript. No framework and no build dependencies beyond Python 3.

```
python build.py                 # write index.html and <project>/index.html, then check every link
node test/check_models.mjs      # compare the browser models with results from the original RTL
python -m http.server 8767      # preview at http://localhost:8767
```

| Path | What it holds |
|---|---|
| `src/<project>.py` | Text, tables and diagrams of one page |
| `build.py` | Project list, colors, artwork and the page template |
| `assets/models.js` | JavaScript models of the RTL: cache self-test, MASH modulator, table multiplier |
| `assets/demos.js` | The interactive demos |
| `assets/site.js` | Line charts and arrow-key navigation |
| `test/` | Model checks. `mash_rtl.json` is output from the Verilog in Icarus Verilog 12 |

Edit the files in `src/`, not the generated `index.html` files.

Author: Pei-yu Xie
