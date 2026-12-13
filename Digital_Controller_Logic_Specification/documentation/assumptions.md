# Logic specification and assumptions

## Boolean behavior

`output_y = (~reset) & enable & input_a & input_b`

The output is 1 only when reset=0, enable=1, input_a=1, and input_b=1. For every other binary combination, output is 0.

## Signal assumptions

- `reset` is active-high in the supplied truth-table behavior: reset=1 forces output_y=0.
- `enable` is active-high.
- `reset`, `enable`, `input_a`, and `input_b` are single-bit binary inputs (0 or 1).
- `output_y` is a single-bit combinational output.
- `case_id` is a synthetic identifier and is preserved as text.
- Missing or non-binary values are rejected by the Python validation script. This is an added data-quality rule, not behavior specified by the original truth table.

## Clock/reset assumptions

The supplied CSV schema contains no clock field and the task defines a truth table, not a clocked interface. Therefore this specification and RTL implementation are combinational and have no clock. The reset input is an active-high combinational override, not a synchronous or asynchronous flip-flop reset. If a sequential implementation is later required, its clock edge and reset timing must be specified separately.

## Limitations

The practice data contains only binary values and does not define timing, propagation delay, setup/hold requirements, or a clock frequency. The design is a logic specification exercise, not a complete timing-closed hardware design.
