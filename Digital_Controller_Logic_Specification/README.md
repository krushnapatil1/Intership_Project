# Digital Controller Logic Specification 

## Project objective
Specify and validate a fictional digital controller using the supplied synthetic practice CSV data. The required internship deliverable is a truth table with documented clock/reset assumptions and validation evidence.

## Logic equation

`output_y = (~reset) & enable & input_a & input_b`

## Folder guide

- `input/`: unchanged copies of the supplied CSV inputs and validation template.
- `python/`: Python script that generates the truth table, processed data, and validation results.
- `output/`: generated CSV deliverables.
- `rtl/`: combinational Verilog implementation.
- `testbench/`: exhaustive 16-vector Verilog testbench.
- `documentation/`: assumptions and limitations.
- `evidence/`: place terminal logs and screenshots here.

## Run the Python flow

From this project directory:

```bash
python python/specify_logic.py
```

Expected result: 16 truth-table rows, 16 processed practice records, all supplied expected outputs matched, and three validation tests passed.

## Run the Verilog simulation

With Icarus Verilog installed, from this project directory:

```bash
iverilog -o output/simulation.vvp rtl/digital_controller.v testbench/tb_digital_controller.v
vvp output/simulation.vvp
```

Expected result: all 16 binary input combinations match the Boolean equation.

## Assumptions

See `documentation/assumptions.md`. The source data has no clock signal, so the implementation is combinational. Reset is active-high and forces the output low.

## Validation

The Python validation includes one valid normal case and two synthetic negative data-quality tests: a missing input and a non-binary input. These negative-test rejection rules are documented additions, not original dataset behavior. The Verilog testbench exhaustively checks all 16 binary combinations.

## Data handling

The original supplied CSV files are retained under `input/`. Generated files are written separately under `output/`. The practice data is synthetic; no real customer or production data is used.
