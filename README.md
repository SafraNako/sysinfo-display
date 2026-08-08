# sysinfo-display

[![Tests](https://github.com/SafraNako/sysinfo-display/actions/workflows/tests.yml/badge.svg)](https://github.com/SafraNako/sysinfo-display/actions/workflows/tests.yml)

A `neofetch`-style system info panel — OS, kernel, uptime, CPU, memory,
disk, all in one glance, with a small ASCII logo alongside because that's
half the appeal of these tools.

## Usage

```bash
sysinfo
```

```
     .--.       Okan-KURU.local
    |o_o |      ---------------
    |:_/ |      OS: Darwin 22.6.0
   //   \ \     Kernel: Darwin Kernel Version 22.6.0: Tue Jul 15
  (|     | )    Uptime: 22 days, 13 hours, 42 minutes
 /'\_   _/`\    CPU: 2 cores (4 logical) — 52% used
 \___)=(___/    Memory: 4.8 GB / 8.0 GB (71%)
                Disk (/): 88.0 GB / 465.6 GB (19%)
                Python: 3.13.14
```

```bash
# Machine-readable, for scripting/monitoring
sysinfo --json

# Report a different mount point
sysinfo --disk-path /Volumes/External
```

## Installation

```bash
git clone https://github.com/SafraNako/sysinfo-display.git
cd sysinfo-display
pip install -e .
```

Uses `psutil` for CPU/memory/uptime (the stdlib doesn't expose those
portably) and `shutil.disk_usage` for disk, which is stdlib and doesn't
need it.

## Development

```bash
pip install -e ".[dev]"
pytest -v
```

The number-formatting (`format_bytes`, `format_uptime`) is pure and tested
against known inputs. The system-reading layer (`collect.py`) is tested
against whatever machine actually runs the tests — no mocking of
`psutil`/`platform` — checking invariants that must hold on any real host
(core count ≥ 1, used memory ≤ total, percentages in range) rather than
fixed values, since the whole point of these numbers is that they vary by
machine.

## License

MIT — see [LICENSE](LICENSE).
