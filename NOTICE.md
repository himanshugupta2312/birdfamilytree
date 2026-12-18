# Attribution

| What | Source | Licence |
|---|---|---|
| Dated tree of birds | [AvesData 1.7](https://github.com/McTavishLab/AvesData), McTavish et al. 2025 ([PNAS](https://doi.org/10.1073/pnas.2409658122)) | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| Species names and the crosswalk to the tree | Clements, J. F., P. C. Rasmussen, T. S. Schulenberg, M. J. Iliff, J. A. Gerbracht, D. Lepage, A. Spencer, S. M. Billerman, B. L. Sullivan, M. Smith, and C. L. Wood. 2025. The eBird/Clements checklist of Birds of the World: v2025. Cornell Lab of Ornithology (citation as Cornell suggests on its [download page](https://www.birds.cornell.edu/clementschecklist/introduction/updateindex/october-2025/2025-citation-checklist-downloads/)). Cornell's pages state no licence; only the citation request. GBIF lists the dataset as CC BY 4.0 (third party). | Cite; no licence stated by Cornell |
| Bird illustrations | [huashu-bird-sticker](https://github.com/alchaincyf/huashu-bird-sticker) by alchaincyf (Huashu), AI generated artwork. Loaded from the original repository, not copied here | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| Weight, habitat, movement, IUCN status | The [Birding Wrapped](https://github.com/himanshugupta2312/bird-wrapped) bird data: AviList Core Team, *AviList: The Global Avian Checklist v2026*, avilist.org (its Terms of Reference say it is open access under a Creative Commons licence; CC BY 4.0 is what the v2025 listing and huashu-bird-sticker's notice give, and v2026 is assumed the same) and AVONET (CC BY 4.0 per huashu-bird-sticker's notice), both via huashu-bird-sticker | CC BY 4.0 |

**Taxonomy version.** The tree, the species list and the names follow the 2025 eBird/Clements checklist, which is the newest version AvesData has a dated tree for. eBird released a 2026 update (splits, lumps, renamed species), so a species on a newer list can fail to match and will not light up. On the author's own list, 2 of 1,376 taxa did not match (Prairie Willet, Yellow-billed Whistling-Thrush). Weight, habitat and status come from the AviList v2026 based Birding Wrapped data, so those two sources can differ on a few species.

`site/data/birds.js` is a compact form of the tree (parent and branch length per node) joined to species names; it changes only the format, not the dates.

Ages are estimates and differ between studies. This is an independent personal project, not affiliated with or endorsed by eBird, the Cornell Lab of Ornithology or the authors of the datasets above. Your own photos and recordings come from the Cornell Lab's Macaulay Library through its media download address, are shown only to you, and carry an ML number credit. Portrait file names are requested from GitHub and jsDelivr, which can therefore see which species a visitor opens.

The code in this repository is released under the MIT licence in `LICENSE`.
