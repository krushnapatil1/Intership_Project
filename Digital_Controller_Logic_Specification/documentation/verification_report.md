# Digital Controller Verification Report

## 1. Introduction

This document describes the verification activities performed for the Digital Controller Logic Specification project.

Verification was performed using Python validation and Verilog simulation.

## 2. Python Validation

The Python script was executed using:

`python python/specify_logic.py`

### Execution results

- Practice records read: 16
- Truth-table combinations generated: 16
- Practice-data matches: 16/16

### Validation test cases

| Test ID | Test Description | Expected Result | Observed Result |
|---|---|---|---|
| T01 | Normal valid input | 1 | 1 |
| T02 | Missing input_a | REJECT | REJECT |
| T03 | Invalid non-binary input_a = 2 | REJECT | REJECT |

### Python validation summary

All three validation tests passed.

The missing-input and non-binary rejection checks are additional data-quality validation rules implemented for this project.

## 3. RTL Simulation

The RTL design was verified using Icarus Verilog.

### Compilation command

`iverilog -o output/simulation.vvp rtl/digital_controller.v testbench/tb_digital_controller.v`

### Simulation command

`vvp output/simulation.vvp`

### Simulation methodology

The testbench is located at:

`testbench/tb_digital_controller.v`

The testbench performs the following operations:

1. Instantiates the digital_controller module.
2. Initializes and applies input combinations.
3. Generates all 16 possible combinations of four binary inputs.
4. Calculates the expected output using the Boolean expression.
5. Compares the expected output with the actual RTL output.
6. Reports mismatches, if any.
7. Displays the final simulation status.

## 4. Simulation Results

| Parameter | Result |
|---|---|
| Total input combinations | 16 |
| Combinations tested | 16 |
| Expected output mismatches | 0 |
| Simulation status | PASS |

The simulation confirmed that all 16 binary input combinations produced the expected output.

## 5. Waveform Verification

A Value Change Dump (VCD) file was generated during simulation.

Waveform file:

`output/digital_controller.vcd`

The waveform was inspected using a compatible waveform viewer.

The following signals were checked:

- reset
- enable
- input_a
- input_b
- output_y

The waveform confirms the combinational behaviour of the controller.

## 6. Evidence

Screenshots of the project execution and verification are stored in the `evidence/` directory.

| Evidence | Description |
|---|---|
| 01_pyhton_execution.png.png | Python script execution |
| 02_truth_table.png.png | Generated truth table |
| 03_validation_results.png.png | Python validation results |
| 04_rtl_code.png.png | Verilog RTL source code |
| 05_testbench_code.png.png | Verilog testbench source code |
| 06_simulation_results.png.png | Simulation output |
| 07_waveform.png.png | Waveform verification |

## 7. Final Verification Summary

The Digital Controller Logic Specification project successfully completed:

- Python-based truth-table generation.
- Practice-data comparison.
- Three Python validation tests.
- Verilog RTL implementation.
- Exhaustive simulation of all 16 binary input combinations.
- Waveform inspection.

**Final result: PASS**

All tested outputs matched the expected Boolean logic behaviour.