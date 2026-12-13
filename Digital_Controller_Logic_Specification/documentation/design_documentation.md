# Digital Controller Design Documentation

## 1. Introduction

This document describes the design and implementation of a fictional digital controller using Python and Verilog HDL.

The project uses synthetic CSV practice data to generate a truth table, process input combinations, and validate the expected output.

## 2. Design Objective

The objective is to implement the following Boolean expression:

**output_y = (~reset) & enable & input_a & input_b**

The controller produces a HIGH output only when reset is LOW and enable, input_a, and input_b are HIGH.

## 3. Project Architecture

The project consists of the following major components:

1. Input CSV files
2. Python automation script
3. Generated output CSV files
4. Verilog RTL design
5. Verilog testbench
6. Simulation and waveform verification

## 4. Python Implementation

The Python script is located at:

`python/specify_logic.py`

### Main functions

- Reads the supplied synthetic CSV input files.
- Generates all 16 possible input combinations.
- Calculates the expected controller output using the Boolean expression.
- Compares the calculated output with the supplied practice data.
- Performs validation checks.
- Generates output CSV files.

### Generated files

| File | Description |
|---|---|
| truth-table.csv | Contains all 16 input combinations and their outputs |
| working-output.csv | Contains processed practice records and output comparisons |
| validation-results.csv | Contains validation test results |

All generated files are stored in the `output/` directory.

## 5. RTL Design

The Verilog RTL module is located at:

`rtl/digital_controller.v`

### Input signals

- reset
- enable
- input_a
- input_b

### Output signal

- output_y

### Logic implementation

The RTL implements the Boolean expression:

**output_y = (~reset) & enable & input_a & input_b**

The design is combinational because the supplied specification does not include a clock signal.

No flip-flops or registers are required.

## 6. Design Behaviour

- When reset is HIGH, output_y remains LOW.
- When enable is LOW, output_y remains LOW.
- When input_a is LOW, output_y remains LOW.
- When input_b is LOW, output_y remains LOW.
- When reset is LOW and all other inputs are HIGH, output_y becomes HIGH.

## 7. Tools Used

| Tool | Purpose |
|---|---|
| Python | Data processing and truth-table generation |
| Verilog HDL | RTL design implementation |
| Icarus Verilog | RTL compilation and simulation |
| GTKWave or compatible waveform viewer | Waveform inspection |
| Visual Studio Code | Code editing and project management |
| PowerShell | Running commands |

## 8. Conclusion

The digital controller was implemented using Verilog HDL and supported by Python-based data processing.

The design follows the specified Boolean expression and is verified using an exhaustive testbench covering all 16 possible binary input combinations.