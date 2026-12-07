# Memory Types and Characteristics Explorer

**EEM713 – Computer Architecture · Problem Statement 11**

An interactive, static Virtual Lab for learning how eleven memory technologies work and how their trade-offs affect system design.

## Features

- Dataset-driven overview and live counts for 11 technologies, volatility, access classes and families.
- Search plus intersecting volatility, access, family, write-capability, density and relative-cost filters; sortable card/table views.
- Individual profiles with principles, mechanisms, representative timing, capability, endurance caveats, applications, pros/cons and source links.
- Two-way comparison with presets and a saved selection list.
- Visual analytics for representative latency, volatility, access method, read/write capability, relative cost and density.
- Classification lab that dynamically evaluates explicit constraints and reports each reason.
- Six lessons, a guided investigation procedure, and three separate five-question tests.
- Quiz scores and attempt history and theme preference persist in localStorage.
- Responsive layout, keyboard-accessible controls, visible focus and reduced-motion-friendly design.

## Technology

HTML5, CSS3, vanilla JavaScript ES modules, Node.js built-in assertions for tests. No backend, frameworks, external runtime dependencies, or chart CDN are required. Charts use responsive CSS bars so the app remains self-contained.

## Run locally

Install Node.js 18 or later. In the project directory:

```sh
npm test
```

For the website, run a static file server (ES modules need HTTP, not `file://`):

```sh
npx serve .
```

Then open the local URL printed by the server. Alternatively use `python -m http.server 8000` and visit `http://localhost:8000`.

## Tests

```sh
npm test
```

The lightweight executable checks in `tests/logic.test.js` cover required data fields, combined filter intersection, numerical sorting, unit conversion and null values, quiz scoring, and recommendation matching. They run with Node and no installed package dependencies.

## Vercel deployment

Import this directory as a Vercel project with the **Other** framework preset, no build command, and `.` as output directory. Or install the Vercel CLI and run:

```sh
vercel
```

For production deployment, run `vercel --prod`. `vercel.json` sets static output and clean URLs. No deployment is claimed by this submission.

## Technical assumptions

Latency data are representative orders of magnitude, not device guarantees. SRAM/DRAM and SDRAM timings vary with implementation and interface. The SDRAM representation refers to classic SDR SDRAM, not all DDR generations. NAND page latency is not host-visible SSD latency. Relative cost and density labels are broad educational categories, not fixed numerical claims. No incomparable endurance types are forced onto a single numeric scale. Magnetic disk latency involves mechanical positioning; tape access is position-dependent and sequential. Read the linked sources and specific datasheets for engineering decisions.

The selection lab uses transparent, equal-weight rule checks. It is a learning aid and does not claim a universally best technology.

## Project structure

```text
index.html
src/data.js          central 11-type dataset
src/logic.js         filters, sorting, conversion, scoring, recommendations
src/app.js           UI and interactions
src/styles.css       responsive design system
tests/logic.test.js  automated checks
docs/                report and hand calculations
vercel.json
```

## References

Primary and educational links are listed per memory profile and in [docs/report.md](docs/report.md). This includes Micron SRAM/DRAM references, JEDEC standards, flash manufacturer documentation, and HDD/tape references. Refer to a specific component datasheet for guaranteed values.

## Interface structure

The navigation follows the Virtual Labs experiment flow: Aim, Theory, Pre-test, Procedure, Simulation, Post-test, and References. Memory exploration, comparisons, analytics, and the classification quiz are grouped as supporting tools. The design uses a compact institutional header, persistent section tabs, a clear experiment title and breadcrumb, focused content panels, and a consistent footer. This was informed by the [DAA Virtual Lab home page](https://daa-dei.vlabs.ac.in/) and its [experiment section navigation](https://daa-dei.vlabs.ac.in/exp/divide-conquer-sorting/).

Color tokens now match the reference lab's shared theme: Virtual Labs blue (#2c99ce), Bootstrap link blue (#337ab7), orange divider (#ff6600), green interaction state (#77bb41), cyan accent (#3ec1d5), white content canvas and near-black footer (#111). Open Sans and Raleway are used with local fallbacks, consistent with the reference stylesheet.
