from sysinfo_display.format import format_bytes, format_uptime


def test_format_bytes_under_1kb():
    assert format_bytes(500) == "500 B"


def test_format_bytes_kb():
    assert format_bytes(1536) == "1.5 KB"


def test_format_bytes_gb():
    assert format_bytes(2 * 1024**3) == "2.0 GB"


def test_format_bytes_zero():
    assert format_bytes(0) == "0 B"


def test_format_uptime_minutes_only():
    assert format_uptime(150) == "2 minutes"


def test_format_uptime_singular_minute():
    assert format_uptime(60) == "1 minute"


def test_format_uptime_hours_and_minutes():
    assert format_uptime(3 * 3600 + 5 * 60) == "3 hours, 5 minutes"


def test_format_uptime_days_hours_minutes():
    seconds = 2 * 86400 + 4 * 3600 + 10 * 60
    assert format_uptime(seconds) == "2 days, 4 hours, 10 minutes"


def test_format_uptime_zero_shows_zero_minutes():
    assert format_uptime(0) == "0 minutes"


def test_format_uptime_omits_trailing_zero_minutes_when_a_day_is_present():
    seconds = 1 * 86400 + 30  # 1 day, 0 hours, 0 minutes (30s rounds down)
    assert format_uptime(seconds) == "1 day"
