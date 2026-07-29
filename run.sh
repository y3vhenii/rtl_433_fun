#!/bin/bash

# Record signals
rtl_433 -F csv -T $1 > signal_capture.csv
# Process remote signals
python3 interpret_signals.py
# Cleanup CSV file
rm signal_capture.csv
