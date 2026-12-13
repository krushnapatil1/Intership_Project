# Digital Controller Logic Specification

## 1. Objective

The objective of this project is to design and validate a fictional digital controller using the supplied synthetic CSV practice data.

The project generates a complete truth table, implements the Boolean logic in Verilog, and verifies the design through simulation.

## 2. Input Signals

| Signal | Description |
|---|---|
| reset | Active-high reset signal |
| enable | Enables controller operation |
| input_a | First data input |
| input_b | Second data input |

## 3. Output Signal

| Signal | Description |
|---|---|
| output_y | Controller output |

## 4. Boolean Expression

The controller output is defined as:

**Y = (~reset) & enable & input_a & input_b**

The output becomes HIGH only when reset is LOW and all three remaining inputs are HIGH.

## 5. Truth Table

| reset | enable | input_a | input_b | output_y |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 0 | 1 | 0 |
| 0 | 0 | 1 | 0 | 0 |
| 0 | 0 | 1 | 1 | 0 |
| 0 | 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 | 0 |
| 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 | 0 |
| 1 | 0 | 1 | 1 | 0 |
| 1 | 1 | 0 | 0 | 0 |
| 1 | 1 | 0 | 1 | 0 |
| 1 | 1 | 1 | 0 | 0 |
| 1 | 1 | 1 | 1 | 0 |

## 6. Clock and Reset Assumptions

- The supplied dataset does not contain a clock signal.
- Therefore, the design is implemented as combinational logic.
- No flip-flops or sequential elements are required.
- Reset is active-high.
- When reset is HIGH, output_y is forced LOW.

## 7. Expected Behaviour

The output is HIGH only for the input combination:

reset = 0, enable = 1, input_a = 1, input_b = 1.

For all other combinations, output_y is LOW.

## 8. Generated Deliverable

The complete truth table is also available in:

`output/truth-table.csv`