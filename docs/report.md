# Project Report — Memory Types and Characteristics Explorer

**EEM713 Computer Architecture · Problem Statement 11**  
**Virtual Lab report · Static frontend implementation**

## 1. Introduction and problem statement

Computer systems use multiple memory technologies because no single medium provides the best combination of latency, capacity, cost per bit, persistence and rewrite behavior. This Virtual Lab teaches those choices through searchable profiles, side-by-side comparisons, visual summaries, guided lessons, quizzes and a rule-based selection experiment. It is designed for a learner encountering memory organization for the first time.

The key learning distinction is that properties are independent. Volatility concerns data retention when power is removed; access method concerns how a location is reached; read/write granularity describes operations; and endurance describes a specific technology's wear or reliability constraints.

## 2. Objectives and requirements

The project covers all eleven assigned technologies with structured data: SRAM, DRAM, SDRAM, ROM, PROM, EPROM, EEPROM, NOR Flash, NAND Flash, Magnetic Disk and Magnetic Tape. Learners can search and intersect filters, sort, inspect profiles, compare options, explore charts, classify media, perform guided requirements matching, study six foundational lessons, and complete three five-question assessments. Quiz attempts and theme preference are stored locally. The site is a static HTML/CSS/JavaScript ES-module application without a backend.

## 3. Technologies and educational treatment

| Family | Technologies | Core distinction |
|---|---|---|
| Semiconductor volatile | SRAM, DRAM, SDRAM | Latch versus capacitor; DRAM refresh; SDRAM clocked interface |
| Read-only / programmable | ROM, PROM, EPROM, EEPROM | Factory fixed, one-time programmable, UV erasable, electrically erasable |
| Flash | NOR, NAND | Random-read/code use versus dense page/block storage |
| Secondary magnetic | Disk, Tape | Direct sector access with mechanical delay versus sequential retrieval |

Data records include a principle, storage mechanism, volatility, access explanation, access-time range and unit, qualitative cost and density, read/write/erase capability, endurance caveat, refresh requirement, applications, advantages, disadvantages, distinguishing traits and source URLs. Numerical figures are representative and explicitly qualified. Relative cost/density labels avoid false precision. Endurance is not forced into a single misleading scale: RAM and magnetic media are not assigned flash P/E counts.

## 4. Architecture and design

`src/data.js` is the central technology dataset. `src/logic.js` contains filtering, sorting, unit conversion, quiz scoring and selection matching. `src/app.js` renders the views and connects user actions. `src/styles.css` supplies responsive layout, focus states, theme variables and mobile behavior. `index.html` defines semantic navigation and the accessible detail dialog. The deployment is static and has no API or database dependency.

The portal-level navigation provides Introduction, Objective, List of experiments, Target Audience, Course Alignment and Feedback. Opening the experiment reveals Aim, Theory, Pretest, Procedure, Simulation, Posttest, References, Contributors and Feedback. Explorer, comparison, analytics, selection and quiz tools are grouped under Simulation. The UI uses the reference Virtual Labs color tokens, logo, fonts, breadcrumbs, experiment sidebar and black footer. Controls are functional: navigation changes views, filters update results, cards and table links open profiles, comparison selectors update comparisons, requirement inputs recalculate results, and quizzes save attempts.

## 5. Functional modules

The overview counts technologies and categories from the dataset. Explorer provides keyword search, six filter dimensions and card/table layouts. Comparison supports presets for related technology pairs and an all-type selector by changing the two sides. Analytics summarizes representative access scales and categorical distributions; endurance remains explanatory because its measures are not comparable. Classification returns matching and non-matching records with criterion-level reasons. Learning Center presents six lessons and a six-step investigation procedure. The pre-test, classification quiz and post-test each contain exactly five questions and score one point per correct answer. Attempt history is stored in localStorage.

## 6. Verification and test methodology

Automated checks are dependency-free and run with `npm test`. They assert dataset completeness, combined filter intersection, numeric sorting, unit conversion, null handling, quiz score calculation and recommendation output. The reproducible calculations are in `docs/verification.md`.

**Filter calculation:** Flash Memory AND Non-volatile. NOR and NAND satisfy both; all other nine records fail the family criterion. Expected and logic result: `nor`, `nand`.

**Sorting calculation:** 2.5 ns (SRAM) < 15 ns (SDRAM) < 70 ns (DRAM); NAND's representative 50 µs is 50,000 ns; disk's 10 ms is 10,000,000 ns. Tape has no scalar value and sorts last. The logic yields `sram`, `sdram`, `dram` as its first three and `tape` last.

**Quiz calculation:** Given `a,b,x` and keys `a,b,c`, exact matches are positions 1 and 2: 2/3 correct. `scoreQuiz` returns 2. The interactive quizzes display scores out of five.

**Recommendation calculation:** Non-volatile AND Sequential yields Tape as the only full match. Disk is non-volatile but direct; volatile memories fail retention and access. Each displayed record identifies which criteria passed.

## 7. Limitations and future work

Performance and relative cost/density depend on implementation and generation. The representative SDRAM figure concerns classic SDR SDRAM and cannot characterize every DDR interface. NAND page read is not SSD host latency. HDD latency depends on workload and rotational delay. Tape access depends on current position, so no fixed random-access number is supplied. Future work could add sourced product profiles, a true plot library, local export of quiz history and user-selectable weighting in the selection experiment.

## 8. Conclusion

The project makes memory classification an active exercise rather than a static list. Its shared dataset supports the explorer, comparisons, analytics, quiz and recommendation lab, while explicit caveats preserve distinctions that broad numeric comparisons can obscure. It is ready to run as a static site and can be deployed using the included Vercel configuration.

## References

- Micron, [SRAM](https://www.micron.com/products/memory/sram) and [DRAM](https://www.micron.com/products/memory/dram) product information.
- JEDEC, [Standards documents](https://www.jedec.org/standards-documents).
- Microchip, [Memory products](https://www.microchip.com/en-us/products/memory).
- Infineon, [NOR Flash](https://www.infineon.com/cms/en/product/memories/nor-flash/).
- Kioxia, [NAND Flash overview](https://americas.kioxia.com/en-us/business/memory/nand.html).
- Seagate, [Hard drives](https://www.seagate.com/gb/en/products/hard-drives/).
- IBM, [Tape storage](https://www.ibm.com/products/tape-storage).
- Encyclopaedia Britannica, [Read-only memory](https://www.britannica.com/technology/read-only-memory).

Manufacturer category pages establish technology context; a device datasheet is required for guaranteed specifications.


The experiment navigation pattern was informed by the [DAA Virtual Lab](https://daa-dei.vlabs.ac.in/) home page and a representative [sorting experiment](https://daa-dei.vlabs.ac.in/exp/divide-conquer-sorting/), whose recurring sections include Aim, Theory, Pretest, Procedure, Simulation, Posttest and References. This project adapts that information architecture to the memory lab and keeps the explorer, comparison, analytics and selection tools accessible as supporting modules.

The shared color system follows the reference stylesheet: Virtual Labs blue (#2c99ce), link blue (#337ab7), orange section divider (#ff6600), green hover state (#77bb41), cyan accent (#3ec1d5), white content background, and near-black footer (#111). Open Sans and Raleway are loaded with fallback fonts.


