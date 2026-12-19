#!/usr/bin/env python3
"""Convert Linux process CPU ticks into elapsed CPU time"""
import argparse
p = argparse.ArgumentParser(description=__doc__)
p.add_argument('ticks',type=int)
p.add_argument('hz',type=int)
a = p.parse_args()
if a.ticks<0 or a.hz<=0:
    p.error('Ticks must be nonnegative and CLK_TCK positive')
seconds, rem = divmod(a.ticks,a.hz)
print(f'{seconds+rem/a.hz:.6f} CPU seconds')
