# Hand-calculated verification

These checks use the exact rules and entries in `src/data.js` and `src/logic.js`. Run `npm test` for independent automated regression checks. The "application result" below is the result produced by applying those same visible rules; none of these are represented as browser automation.

## Case 1: Combined filters

1. **Objective:** Verify multiple filters intersect.
2. **Inputs:** Family = Flash Memory; volatility = Non-volatile.
3. **Rule:** Include a record only if `category === "Flash Memory" AND volatility === "Non-volatile"`.
4. **Manual calculation:** NOR Flash: both true. NAND Flash: both true. SRAM, DRAM, SDRAM: family false. ROM, PROM, EPROM, EEPROM: family false. Magnetic Disk and Tape: family false.
5. **Expected output:** NOR Flash, NAND Flash.
6. **Application output:** `nor`, `nand` (2 of 11).
7. **Match:** Yes. The automated intersection assertion passes.
8. **Conclusion:** Filters are combined as an intersection, not an either/or union.

## Case 2: Numeric access-time ascending order

1. **Objective:** Check sorting across units and unknown values.
2. **Inputs:** Sort all entries by representative access-time `value`, ascending. Values are normalized to nanoseconds in the dataset. Tape has no single numeric access time (`null`).
3. **Rule:** Ascending numerical sort; null values remain after known values.
4. **Manual calculation:** SRAM = 2.5 ns. SDRAM = 15 ns. DRAM = 70 ns. EEPROM and several ROM families = 100 ns (stable ties follow input order). NOR = 70 ns. NAND page read = 50,000 ns (50 us). Disk = 10,000,000 ns (10 ms). Tape = N/A. Therefore the first three are 2.5 < 15 < 70 ns; ties at 70 follow original order (DRAM before NOR).
5. **Expected output:** SRAM, SDRAM, DRAM, ..., NOR Flash, ..., NAND Flash, ..., Magnetic Disk, Magnetic Tape.
6. **Application output:** First three `sram`, `sdram`, `dram`; last `tape`.
7. **Match:** Yes. Automated sort and null assertions pass.
8. **Conclusion:** Numeric sorting preserves units represented as ns and does not treat N/A as zero.

## Case 3: Quiz scoring

1. **Objective:** Verify the scoring formula.
2. **Inputs:** Three-item test fixture answers: supplied `a, b, x`; correct keys `a, b, c`.
3. **Rule:** Score = count of positions where supplied answer exactly equals the answer key. Percentage = score / question count * 100.
4. **Manual calculation:** Position 1: a equals a, 1 point. Position 2: b equals b, 1 point. Position 3: x does not equal c, 0 points. Total = 1+1+0 = 2/3; percentage = 66.7% (rounded to one decimal).
5. **Expected output:** 2 correct.
6. **Application output:** `scoreQuiz` returns 2. The user-facing tests use five questions and show `score / 5`.
7. **Match:** Yes; automated scoring assertion passes.
8. **Conclusion:** The score counts exact correct answers, one point each.

## Case 4: Selection lab rule check

1. **Objective:** Verify recommendation matching and explainable criteria.
2. **Inputs:** volatility = Non-volatile; access = Sequential.
3. **Rule:** Match only when both equality tests pass.
4. **Manual calculation:** Tape is non-volatile and sequential: 2/2. Disk is non-volatile but direct: 1/2. Every other memory fails the sequential criterion, and volatile RAM also fails retention.
5. **Expected output:** Tape is the sole complete match; other records display failed criterion labels.
6. **Application output:** Only `tape` has `match: true`; each result carries two criterion checks.
7. **Match:** Yes; automated recommendation assertion passes.
8. **Conclusion:** The result is derived from explicit rules and exposes its reasoning.
