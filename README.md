# Task 03 — Digital Controller (Simulated Testbench)

**SWYNEX Technologies | VLSI Design Internship | Curriculum V2 / Task 03**

## Project purpose
A small, reproducible Python testbench simulates a fictional digital controller using the supplied practice truth table and compares observed output against the expected output in the input CSV. This is a synthetic practice exercise, not a real client design or hardware implementation.

## Controller behavior / documented assumption
The supplied 16-row practice table is interpreted as a 1-bit controller output:

`output = (reset == 0) AND (enable == 1) AND (input_a == 1) AND (input_b == 1)`

Thus reset is active-high and forces output low; when reset is low, the output is high only if enable, input_a, and input_b are all high. This interpretation is inferred from the screenshot's example truth table. Confirm with your internship mentor if another reset polarity or behavior is intended.

## Files
- `practice-data.csv` — reconstructed 16 combinations from the provided screenshot.
- `digital_controller.py` — reference model and binary-input checks.
- `testbench.py` — reads CSV, simulates each row, compares expected/observed values, and writes results.
- `testbench-output.csv` — generated simulation results.
- `validation-template.csv` — three validation scenarios with outcomes/evidence guidance.
- `project-report.pdf` — concise project report.
- `evidence/` — place your own terminal/output screenshots here before submission.

## Requirements
Python 3.9+; no third-party packages are needed for the simulation.

## Run
From this folder:

```bash
python testbench.py
```

Expected console summary:

`Testbench complete: 16 records | PASS=16 FAIL=0 ERROR=0`

The output is written to `testbench-output.csv`.

## Validation
1. **Normal operation:** run the testbench; all 16 truth-table rows should match.
2. **Missing input:** make a temporary copy of `practice-data.csv`, leave a required input cell blank in one row, and run the testbench against that temporary file (or temporarily edit the original and restore it afterward). The row should be marked `ERROR`, not silently filled in.
3. **Constraint violation:** in Python, run `from digital_controller import controller` then `controller(0, 1, 2, 1)`. It should raise `ValueError` because inputs must be binary 0 or 1.

Record the observed evidence in `validation-template.csv`. Do not mark a case passed unless the observed result is actually verified. For V02/V03, the controller/testbench checks are included in the code; the exact manual evidence step is described above.

## Assumptions and limitations
- Input fields are binary values (0/1); output is a single bit.
- The 16 combinations are reconstructed from the screenshots and use synthetic practice values.
- No timing, clock, state machine, metastability, physical hardware, or HDL/RTL behavior is modeled.
- The testbench is software-level functional simulation, not an FPGA/ASIC verification environment.
- No real client data, credentials, or production systems are used.

## Reproducibility
Use the included CSV and Python files, run the command above, and compare the regenerated output. Keep the original input file unchanged when capturing evidence.
