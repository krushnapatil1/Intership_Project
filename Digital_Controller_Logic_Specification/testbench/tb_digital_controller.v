`timescale 1ns/1ps

module tb_digital_controller;
    reg reset;
    reg enable;
    reg input_a;
    reg input_b;
    wire output_y;
    integer i;
    integer errors;
    reg expected_output;

    digital_controller dut (
        .reset(reset),
        .enable(enable),
        .input_a(input_a),
        .input_b(input_b),
        .output_y(output_y)
    );

    initial begin

        $dumpfile("output/digital_controller.vcd");
        $dumpvars(0, tb_digital_controller);

        errors = 0;
        $display("reset enable A B | expected observed");
        for (i = 0; i < 16; i = i + 1) begin
            {reset, enable, input_a, input_b} = i[3:0];
            #10;
            expected_output = (~reset) & enable & input_a & input_b;
            $display("  %b     %b    %b %b |    %b        %b", reset, enable, input_a, input_b, expected_output, output_y);
            if (output_y !== expected_output) begin
                errors = errors + 1;
                $display("ERROR: mismatch at vector %0d", i);
            end
        end
        if (errors == 0)
            $display("TEST PASSED: all 16 combinations matched.");
        else
            $display("TEST FAILED: %0d mismatches.", errors);
        $finish;
    end
endmodule
