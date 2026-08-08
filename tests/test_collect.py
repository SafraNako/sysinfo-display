"""Real calls against this actual machine — no mocking of platform/psutil.
Assertions check invariants that must hold on any machine (core counts
are positive, percentages are in range) rather than exact values, since
the whole point is these numbers vary by host."""
from sysinfo_display.collect import (
    get_cpu_info,
    get_disk_info,
    get_memory_info,
    get_os_info,
    get_uptime_seconds,
)


def test_get_os_info_returns_real_platform_data():
    info = get_os_info()
    assert info.system  # non-empty on every real OS
    assert info.hostname
    assert info.python_version.count(".") >= 1


def test_get_cpu_info_has_at_least_one_core():
    info = get_cpu_info()
    assert info.physical_cores >= 1
    assert info.logical_cores >= info.physical_cores
    assert 0 <= info.usage_percent <= 100


def test_get_memory_info_used_does_not_exceed_total():
    info = get_memory_info()
    assert info.total_bytes > 0
    assert 0 <= info.used_bytes <= info.total_bytes
    assert 0 <= info.percent <= 100


def test_get_disk_info_reflects_real_disk_usage():
    info = get_disk_info("/")
    assert info.total_bytes > 0
    assert 0 <= info.used_bytes <= info.total_bytes
    assert 0 <= info.percent <= 100


def test_get_uptime_seconds_is_positive():
    # This machine has been running at least since this test process
    # started, so uptime must be a real positive number.
    assert get_uptime_seconds() > 0
