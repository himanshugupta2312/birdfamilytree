# Bird Family Tree

Your eBird list on the bird family tree. A turning globe of the 11,167 species on the 2025 eBird/Clements checklist, which includes some extinct species: the species you have seen are lit and pictured, the rest are ghosted. Click a family to go deeper, search for a bird, and open a species card with your first and last sighting, your own photo and a few facts.

**Live:** [birdwrapped.himanshugupta.art/birdfamilytree](https://birdwrapped.himanshugupta.art/birdfamilytree/)

Free, no sign up. Your eBird file is read in your browser and is never uploaded.

## Screenshots

The screenshots use a made-up list of 400 species, not a real eBird export. The portraits are AI illustrations by Huashu (see [NOTICE.md](NOTICE.md)).

![The globe with a list loaded: the species on the list are lit and pictured, with coverage figures in the side panel](docs/globe-with-list.png)

![A species card with the sighting, a few facts and the closest relatives](docs/species-card.png)

<img src="docs/phone.png" alt="The same page on a phone, with the details sheet folded" width="320">

## How it fits with Birding Wrapped

The page is served from the same address as [Birding Wrapped](https://github.com/himanshugupta2312/bird-wrapped) (`/birdfamilytree/`), so a list loaded in one is available in the other. Wrapped keeps a copy of the file in the browser's own storage (IndexedDB database `birding-wrapped`, store `handoff`); this page reads it, and a file chosen here is written back so Wrapped opens the same list. "Forget my file" removes it. Nothing leaves the device.

The last card of Birding Wrapped shows the globe live inside a frame (`/birdfamilytree/?embed=1`) and links here.

## Deploy

This repository is the source. The live site is a copy of `site/` inside the Birding Wrapped repository (`site/birdfamilytree/`), which Vercel deploys. Update it with `node tools/sync-tree.mjs` in that repository.

## Run it locally

```
node preview.mjs      # http://127.0.0.1:5197/birdfamilytree/ (and /wrapped if ../BirdWrapped is next to this folder)
```

Needs Node 18 or newer. Nothing to install.

## Rebuild the data

`site/data/birds.js` is built by `python build.py` from two downloads placed in `raw/` (not in this repository): the dated tree `summary_dated_clements.nex` from AvesData 1.7, and the Clements 2025 crosswalk `crosswalk.csv`. It also reads `../BirdWrapped/site/data/birds.json` for picture paths and life-history facts.

See `NOTICE.md` for credits and licences.
