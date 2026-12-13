# Project Report: Memory Types and Characteristics Explorer

**EEM713 Computer Architecture | Problem Statement 11**

## Scope and retained assignment

This work extends the existing Virtual Lab. It retains SRAM, DRAM, SDRAM, ROM, PROM, EPROM, EEPROM, NOR Flash, NAND Flash, Magnetic Disk and Magnetic Tape as the 11 foundational memory types, marked `isCoreAssignment: true`. The extended module distinguishes physical technologies, variants, architecture concepts, storage devices and optical media.

## Taxonomy and totals

The single `src/data.js` catalog contains 65 records:

| Class | Count | Examples |
|---|---:|---|
| Foundational memory types | 11 | SRAM, DRAM, EEPROM, Magnetic Tape |
| Added unique physical technologies | 7 | MRAM, FeRAM, PCM, ReRAM, CBRAM, core and bubble memory |
| Variants/subtypes | 18 | DDR generations, LPDDR/GDDR/HBM, MROM/OTP/Flash EEPROM, NAND forms |
| Architecture concepts | 14 | Register File, L1/L2/L3, Virtual Memory, Cache/Storage Hierarchy |
| Storage devices | 6 | SSD, USB drive, SD/microSD, eMMC, UFS |
| Optical-media formats | 9 | CD, DVD and Blu-ray ROM/recordable/rewritable formats |

The count is by entity class; an architecture, memory variant or storage product is not counted as a new physical cell technology. Historical core and bubble memory are included among added physical technologies and labeled obsolete/historical.

The Explorer includes reviewed, English-labelled local images for 27 of the 53 catalog IDs shared with the supplied image manifest, plus project-created DRAM, SRAM and 3D NAND schematics redrawn from user-provided references. The other 23 manifest entries are documented in the manual-review list.

## Implementation

The existing vanilla HTML/CSS/JavaScript application is retained. `src/data.js` is the central source for records and timeline milestones. Each record has a unique ID and classification; children point to a parent. Existing core fields remain available. Extended records add maturity, aliases, relationship metadata and object-form source records with organizations, claim notes and access dates. Unavailable scalars remain null and have explanatory display text.

The Explorer now filters by entity kind, category, maturity, volatility and access method, and searches aliases, parent names, mechanisms and applications. Profiles show entity class, parent, maturity, technical notes and cited references. Comparison has 17 starting presets and a selectable basis; compatibility messages identify when entity classes or measurements differ or cannot be ranked. Visual Analytics summarizes foundational records separately from extended entity counts, then offers a sourced milestone timeline and clickable qualitative hierarchy. Theory has expanded lessons and six optional practice sets; the required pre/post tests remain five questions each. Existing navigation, selection lab and procedure are retained.

## Technical accuracy and sourcing

Sources prioritize IEEE IRDS for emerging-memory context, manufacturer/standards documentation for DRAM, NAND, managed storage and HBM, ECMA for optical formats, and the Computer History Museum for historical milestones. Source notes identify which claims a page supports. Relative categories are used only where already supported; new numeric values are not inferred from generic category pages. DDR generations, emerging memories, optical formats and storage devices need device- or standard-specific values for meaningful quantitative engineering comparisons.

Timeline entries deliberately label the event type (deployment, commercial introduction, technology announcement, standardization context or roadmap publication). Dates are not presented as invention dates. See `docs/references.md` for source links and `docs/memory-database.md` for schema and limitations.

## Verification

`npm test` executes 19 automated checks covering the 11 preserved records, unique IDs, source presence, parent integrity, entity classification/counts, DRAM refresh and volatility, ROM/NAND behavior, historical access patterns, optical recording types and capacities, architecture measurement scope, filters, aliases, null-safe sorting, comparison warnings and recommendation logic. `node --check` was run on the application, logic and dataset modules. There is no automated browser test in this project, so browser console and responsive interaction checks remain a manual verification item.

## Limitations

The timeline is a small sourced sample, not a full history. New records describe mechanisms and trade-offs but do not claim universal latency, endurance, density, energy or cost figures. DDR voltage, transfer rate, prefetch and timing comparisons are not populated with generation-specific numbers. Optical media capacity is left to format-level ECMA references rather than generalized across recording variants. The hierarchy uses qualitative tendencies and does not imply every system has identical levels. Maturity tags summarize a broad landscape and can vary between commercial product classes and research implementations.

The application is static and stores quiz attempts/preferences locally. No server-side persistence or device-qualification recommendation is claimed.
