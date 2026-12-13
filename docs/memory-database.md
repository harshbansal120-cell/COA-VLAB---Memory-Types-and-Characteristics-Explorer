# Memory database notes

`src/data.js` exports `memories` (the central catalog) and `memoryTimeline`. It retains established fields used by existing modules and adds:

- `id`: stable unique identifier.
- `isCoreAssignment`: true for the 11 foundational records from the original assignment.
- `entityKind`: `physical-technology`, `memory-variant`, `architecture-concept`, `storage-device`, or `optical-media`.
- `parentId`: optional parent record; null for roots.
- `aliases`: search terms and expanded abbreviations.
- `maturity`: established, limited deployment, prototype/research, or historical/obsolete.
- `technicalDetails`: optional explanatory key/value notes, especially for emerging memory and DRAM families.
- `sources`: legacy `[title,url]` pairs remain supported for the original records; additions use `{title, organization, url, publicationDate, accessed, claims}`.
- `accessTime`, `density`, `costPerBit`, `endurance`, `retention` and `energyConsumption`: use null for unavailable numeric values and display/explanation text for context.

Parent relationships distinguish type from subtype. `DDR` descends from SDRAM, later DDR generations descend from DDR; NAND forms descend from NAND; STT-MRAM descends from MRAM. Architecture concepts and devices do not pretend to have independent cell measurements. Optical entries are media, not drives. Format records distinguish pressed, dye-recordable and phase-change rewritable layers and include qualified nominal capacities; actual user capacity and supported layer count depend on format and drive.

## Count convention

The 11 foundational records are counted separately. There are seven additional physical technologies: five emerging mechanisms (MRAM, FeRAM, PCM, ReRAM, CBRAM) and two historical memories. STT-MRAM is classified as a subtype. There are 18 variant/subtype records, 14 architecture concepts, 6 storage devices and 9 optical media records.

## Limitations

Numbers from different layers (cell latency, interface data rate, host device latency and archival positioning) are not interchangeable. Missing values are not zero. Research measurements are not device guarantees. Source claims and dates are attached to records; product selection requires checking the matching current standard and datasheet.
