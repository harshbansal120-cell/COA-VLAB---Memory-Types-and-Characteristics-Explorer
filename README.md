# Memory Types and Characteristics Explorer

**EEM713 Computer Architecture | Problem Statement 11**

A static Virtual Labs-style learning application that marks 11 foundational memory types from the original assignment and extends them into a sourced, structured catalog of technologies, variants, architecture concepts, devices and optical media.

## Catalog

- 11 foundational memory types from the original assignment are identified by `isCoreAssignment: true`.
- 7 added physical technologies: five emerging memory mechanisms and two historical magnetic memories. STT-MRAM is counted as one of the variants.
- 18 variants and subtypes: DRAM/DDR families, programmable-memory subtypes, and NAND arrangements/cell types.
- 14 architecture concepts, including registers, cache levels, virtual memory and storage hierarchy.
- 6 storage-device entries and 9 optical-media formats.
- Unique IDs, entity kinds, parent relationships, aliases, maturity labels and source claim notes live in one central dataset.

These counts keep physical technologies distinct from architectures and complete devices. STT-MRAM is a child of MRAM; NAND variants are children of NAND; DDR generations are organized under the SDRAM/DRAM family. Cache levels and registers are architecture concepts, SSDs and removable flash are devices, and CDs/DVDs/Blu-ray are optical media.

## Learning tools

- Explorer search includes aliases, mechanisms, parent technology, uses and category; filters cover entity kind, maturity, volatility, access and category.
- Detail panels show taxonomy, maturity, technical notes and references.
- Comparison includes 17 presets, a comparison basis, qualitative visual scales and compatibility explanations for missing or unlike measurements.
- Analytics includes catalog distributions, a sourced event timeline and an interactive qualitative hierarchy.
- Theory adds lessons on registers/cache, DRAM families, flash variants, emerging memories, optical/historical media, SSD architecture and virtual memory.
- Classification quiz has optional focused practice sets for advanced, emerging, DRAM/DDR, flash, hierarchy and historical topics. Required pre-test and post-test remain five questions each.
- Existing guided procedure, selection lab, theme and responsive navigation are retained.

## Run and verify

Requires Node.js 18 or later. Run `npm test`. To serve locally, use `npx serve .` or `python -m http.server 8000`, then open the printed/local URL. ES modules require HTTP rather than `file://`.

No build step or runtime framework is used. The app is static HTML, CSS and vanilla JavaScript modules.

## Catalogue images

There are reviewed, locally served Wikimedia Commons images for 28 of the 53 catalogue IDs shared with the supplied image manifest, plus a project-local DRAM array schematic redrawn from the user-provided reference. Entries without a relevant automatic result are listed in [manual review](docs/image-manual-review.md). Per-image creator, source and licence details are in [image attribution](docs/image-attribution.md). Image search is heuristic; only the reviewed entries are displayed.

## Data and limitations

`src/data.js` is the only catalog and timeline source. Records preserve backward-compatible fields while adding `entityKind`, `parentId`, `aliases`, `maturity`, richer source objects and optional technical details. `null` is used when a scalar value is not responsibly comparable. The new records intentionally avoid fabricated latency, endurance, density, energy and cost values. Product-specific DDR voltage/timing/bandwidth, emerging-memory performance, optical capacity and SSD interface performance require matching standards or device datasheets and are not represented as universal figures. The timeline is a sourced set of milestones, not a complete history. See [database notes](docs/memory-database.md), [references](docs/references.md) and [project report](docs/report.md).

## Deployment

Vercel static output is configured in `vercel.json`. GitHub Actions runs `npm test` on push and pull request. Deployment/push state is independent of this source documentation.
