from __future__ import annotations

import argparse
import json
import sys

from .collect import get_cpu_info, get_disk_info, get_memory_info, get_os_info, get_uptime_seconds
from .format import format_bytes, format_uptime

LOGO = [
    "     .--.     ",
    "    |o_o |    ",
    "    |:_/ |    ",
    "   //   \\ \\   ",
    "  (|     | )  ",
    " /'\\_   _/`\\  ",
    " \\___)=(___/  ",
]


def _lines(os_info, cpu_info, mem_info, disk_info, uptime_seconds) -> list[str]:
    return [
        f"{os_info.hostname}",
        "-" * len(os_info.hostname),
        f"OS: {os_info.system} {os_info.release}",
        f"Kernel: {os_info.version[:40]}",
        f"Uptime: {format_uptime(uptime_seconds)}",
        f"CPU: {cpu_info.physical_cores} cores ({cpu_info.logical_cores} logical) — {cpu_info.usage_percent:.0f}% used",
        f"Memory: {format_bytes(mem_info.used_bytes)} / {format_bytes(mem_info.total_bytes)} ({mem_info.percent:.0f}%)",
        f"Disk ({disk_info.path}): {format_bytes(disk_info.used_bytes)} / {format_bytes(disk_info.total_bytes)} ({disk_info.percent:.0f}%)",
        f"Python: {os_info.python_version}",
    ]


def _render_text(os_info, cpu_info, mem_info, disk_info, uptime_seconds) -> str:
    info_lines = _lines(os_info, cpu_info, mem_info, disk_info, uptime_seconds)
    rows = max(len(LOGO), len(info_lines))
    out = []
    for i in range(rows):
        logo_part = LOGO[i] if i < len(LOGO) else " " * len(LOGO[0])
        info_part = info_lines[i] if i < len(info_lines) else ""
        out.append(f"{logo_part}  {info_part}")
    return "\n".join(out)


def _render_json(os_info, cpu_info, mem_info, disk_info, uptime_seconds) -> str:
    return json.dumps({
        "hostname": os_info.hostname,
        "os": {"system": os_info.system, "release": os_info.release, "machine": os_info.machine},
        "python_version": os_info.python_version,
        "uptime_seconds": uptime_seconds,
        "cpu": {
            "physical_cores": cpu_info.physical_cores,
            "logical_cores": cpu_info.logical_cores,
            "usage_percent": cpu_info.usage_percent,
        },
        "memory": {
            "total_bytes": mem_info.total_bytes,
            "used_bytes": mem_info.used_bytes,
            "percent": mem_info.percent,
        },
        "disk": {
            "path": disk_info.path,
            "total_bytes": disk_info.total_bytes,
            "used_bytes": disk_info.used_bytes,
            "percent": disk_info.percent,
        },
    }, indent=2)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="sysinfo", description="Show system information, neofetch-style.")
    parser.add_argument("--json", action="store_true", help="machine-readable output instead of the logo panel")
    parser.add_argument("--disk-path", default="/", help="filesystem path to report disk usage for")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    os_info = get_os_info()
    cpu_info = get_cpu_info()
    mem_info = get_memory_info()
    disk_info = get_disk_info(args.disk_path)
    uptime_seconds = get_uptime_seconds()

    if args.json:
        print(_render_json(os_info, cpu_info, mem_info, disk_info, uptime_seconds))
    else:
        print(_render_text(os_info, cpu_info, mem_info, disk_info, uptime_seconds))
    return 0


if __name__ == "__main__":
    sys.exit(main())
