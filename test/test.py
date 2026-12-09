
import cocotb
from cocotb.triggers import Timer


@cocotb.test()
async def test_project(dut):

    dut._log.info("Starting 4-bit Digital Counter Test")

    # Initialize inputs
    dut.ena.value = 1
    dut.clk.value = 0
    dut.rst_n.value = 0
    dut.ui_in.value = 0
    dut.uio_in.value = 0

    # Generate one clock cycle and check output
    async def check(expected):

        dut.clk.value = 0
        await Timer(5, units="us")

        dut.clk.value = 1
        await Timer(5, units="us")

        actual = int(dut.uo_out.value)

        assert actual == expected, (
            f"FAIL: Expected={expected}, Actual={actual}"
        )

        dut._log.info(f"PASS: Count={actual}")

        dut.clk.value = 0
        await Timer(1, units="us")

    # Test 1: Reset
    await check(0)

    # Test 2: Hold at zero
    dut.rst_n.value = 1
    dut.ui_in.value = 0

    for _ in range(3):
        await check(0)

    # Test 3: Count from 1 to 15
    dut.ui_in.value = 1

    for expected in range(1, 16):
        await check(expected)

    # Test 4: Rollover from 15 to 0
    await check(0)

    # Continue counting to 4
    for expected in range(1, 5):
        await check(expected)

    # Test 5: Disable and hold at 4
    dut.ui_in.value = 0

    for _ in range(3):
        await check(4)

    # Test 6: Resume counting
    dut.ui_in.value = 1

    await check(5)
    await check(6)

    # Test 7: Reset during counting
    dut.rst_n.value = 0

    await check(0)

    dut._log.info("SUCCESS: All counter tests passed.")
