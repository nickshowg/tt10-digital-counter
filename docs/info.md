
## How it works

This project implements a 4-bit synchronous digital
up-counter using Verilog.

The counter increments by one on every rising edge
of the clock when the enable input is active.

The counter has a range of 0 to 15. When the counter
reaches 15, the next enabled clock cycle returns
the output to zero.

The circuit includes an active-low synchronous reset.
When rst_n is 0, the counter resets to zero on the
next rising clock edge.

When enable is 0 and reset is inactive, the counter
retains its current value.

Applications include digital clocks, frequency
dividers, event counting, and timing circuits.

## How to test

1. Set rst_n to 0 to reset the counter.
2. Apply a rising clock edge.
3. Set rst_n to 1 to release the reset.
4. Set enable to 1 to begin counting.
5. Verify that the counter counts from 0 to 15.
6. Verify that the counter rolls over from 15 to 0.
7. Set enable to 0 and verify that the count holds.
8. Set enable to 1 to resume counting.
9. Assert reset and verify that the counter returns
   to zero on the next rising clock edge.

## Pinout

### Inputs

- clk: Clock
- rst_n: Active-low synchronous reset
- ui_in[0]: Enable

### Outputs

- uo_out[0]: Counter bit 0 (LSB)
- uo_out[1]: Counter bit 1
- uo_out[2]: Counter bit 2
- uo_out[3]: Counter bit 3 (MSB)

All unused output pins are assigned to logic zero.

## External hardware

None.
