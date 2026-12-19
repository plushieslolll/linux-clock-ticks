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

## Test

Run `python3 test_cli.py` to check the command line examples.
