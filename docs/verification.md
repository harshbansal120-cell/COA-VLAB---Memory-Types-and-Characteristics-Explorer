# Verification record

Run `npm test` from the repository root. The dependency-free suite currently reports **19/19 checks passed**. It covers:

- Preservation and source presence for the 11 foundational memory types.
- Unique IDs, allowed record classifications and total entity-class counts.
- Parent integrity, no self-parent loops, and required NAND, STT-MRAM and DDR relationships.
- DRAM-family volatility/refresh, ROM and NAND retention, historical random/sequential access, optical recording distinctions, and abstract architecture measurement scope.
- Repeated-update recommendation behavior, including flash support and one-time/UV erase exceptions.
- Correct concept/device/media classification and historical maturity.
- Combined filtering, alias and parent-name search, maturity filters and chart aggregation from the shared catalog.
- Null-safe time sorting and unit conversion.
- Comparison compatibility warnings for unlike entity classes, missing latency and non-comparable endurance.
- Quiz scoring and criterion-level recommendation results.

The original pre-test and post-test banks remain at five items each in `src/app.js`. The optional classification bank contains 25 questions across selectable focused sets; every answer choice has an explanation shown beside its question.

`node --check src/app.js`, `node --check src/data.js` and `node --check src/logic.js` pass. No browser automation dependency is installed, so interactive rendering and console behavior still need a manual browser check.

## Interpretation limits

The latency values retained from the original assignment are representative and should not be generalized across products. New entries use null for unsupported scalar timing, density, energy, cost and endurance. Timeline dates label the source-supported event type rather than implying an invention date. Quantitative DDR generation tables and format-specific optical capacities need matched standards/device references and are not synthesized from broad family descriptions.
