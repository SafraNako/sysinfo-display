"""Everything that reads real system state — platform/psutil/shutil calls.
Kept separate from format.py so the display math can be tested without
depending on what machine the tests happen to run on.
"""
from __future__ import annotations

import platform
import shutil
import socket
import time
from dataclasses import dataclass

import psutil


@dataclass
class OSInfo:
    system: str
    release: str
    version: str
    machine: str
    hostname: str
    python_version: str


@dataclass
class CPUInfo:
    physical_cores: int
    logical_cores: int
    usage_percent: float


@dataclass
class MemoryInfo:
    total_bytes: int
    used_bytes: int
    percent: float


@dataclass
class DiskInfo:
    path: str
    total_bytes: int
    used_bytes: int
    percent: float


def get_os_info() -> OSInfo:
    return OSInfo(
        system=platform.system(),
        release=platform.release(),
        version=platform.version(),
        machine=platform.machine(),
        hostname=socket.gethostname(),
        python_version=platform.python_version(),
    )


def get_cpu_info() -> CPUInfo:
    return CPUInfo(
        physical_cores=psutil.cpu_count(logical=False) or 1,
        logical_cores=psutil.cpu_count(logical=True) or 1,
        usage_percent=psutil.cpu_percent(interval=0.1),
    )


def get_memory_info() -> MemoryInfo:
    vm = psutil.virtual_memory()
    return MemoryInfo(total_bytes=vm.total, used_bytes=vm.used, percent=vm.percent)


def get_disk_info(path: str = "/") -> DiskInfo:
    usage = shutil.disk_usage(path)
    percent = round(usage.used / usage.total * 100, 1) if usage.total else 0.0
    return DiskInfo(path=path, total_bytes=usage.total, used_bytes=usage.used, percent=percent)


def get_uptime_seconds() -> float:
    return time.time() - psutil.boot_time()
