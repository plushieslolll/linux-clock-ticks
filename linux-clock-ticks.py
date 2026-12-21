#!/usr/bin/env python3
"""Convert Linux process CPU ticks into elapsed CPU time"""
import json
import argparse
from fractions import Fraction
p = argparse.ArgumentParser(description=__doc__)
p.add_argument('ticks',type=int)
p.add_argument('hz',type=int)
p.add_argument('--jsonl', action='store_true', help='Write one JSON object per result')
a = p.parse_args()
if a.ticks<0 or a.hz<=0:
    p.error('Ticks must be nonnegative and CLK_TCK positive')
micros = round(Fraction(a.ticks * 1_000_000, a.hz))
seconds, remainder = divmod(micros, 1_000_000)
if a.jsonl:
    print(json.dumps({
        'ticks': a.ticks,
        'hz': a.hz,
        'cpu_microseconds': micros,
    }, allow_nan=False))
else:
    print(f'{seconds}.{remainder:06d} CPU seconds')
