# portfolio

Source of https://peiyu-xie.github.io/portfolio/, a page for each of my internships and digital design projects.

Plain HTML, CSS and JavaScript. No framework and no build dependencies beyond Python 3.

```
python build.py                 # write index.html and <page>/index.html, then check every link
node test/check_models.mjs      # compare the browser models with results from the original RTL
python -m http.server 8767      # preview at http://localhost:8767
```

| Path | What it holds |
|---|---|
| `src/<page>.py` | Text, tables and diagrams of one page |
| `build.py` | Page metadata, project timeline, artwork and page templates |
| `src/index.html` | Homepage layout and profile content |
| `assets/style.css` | Shared design and responsive layouts |
| `assets/Peiyu_Xie_Resume.pdf` | Original downloadable résumé PDF |
| `assets/models.js` | JavaScript models of the RTL: cache self-test, MASH modulator, table multiplier, convolution examples, Tetris engine. Also the AXI4 burst split |
| `assets/demos.js` | The interactive demos |
| `assets/site.js` | Line charts and arrow-key navigation |
| `test/` | Model checks. `mash_rtl.json` and `tetris_rtl.json` are output from the Verilog in Icarus Verilog 12 |

Edit the files in `src/`, not the generated `index.html` files.

Author: Pei-yu Xie
