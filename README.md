# linux-clock-ticks

Convert Linux process CPU ticks into elapsed CPU time.

Use utime plus stime from /proc/PID/stat and the output of `getconf CLK_TCK` on the source machine. CPU time can exceed wall time.

## Try it

Requires Python 3.10+ with no third-party packages. Run from the downloaded repository.

```sh
python3 linux-clock-ticks.py 12345 100
```

```text
123.450000 CPU seconds
```

## JSON Lines

Write CPU time in integer microseconds as newline-delimited JSON for use in scripts. The default text output stays unchanged.

```sh
python3 linux-clock-ticks.py --jsonl 12345 100
```

First output record

```json
{"ticks": 12345, "hz": 100, "cpu_microseconds": 123450000}
```

## Test

Run `python3 test_cli.py` to check the command line examples.
