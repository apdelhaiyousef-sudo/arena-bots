#!/usr/bin/env python3
# NVGT passes an empty argument to aapt2 link which aapt2 treats as an input file.
# Drop empty arguments and call the real aapt2.
import os, sys
real = os.path.join(os.path.dirname(os.path.abspath(__file__)), "aapt2.real")
os.execv(real, [real] + [a for a in sys.argv[1:] if a != ""])
