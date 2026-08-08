import json

from sysinfo_display.cli import main


def test_text_output_includes_expected_sections(capsys):
    rc = main([])
    out = capsys.readouterr().out
    assert rc == 0
    assert "OS:" in out
    assert "CPU:" in out
    assert "Memory:" in out
    assert "Disk (" in out
    assert "Python:" in out


def test_json_output_is_valid_and_has_expected_keys(capsys):
    rc = main(["--json"])
    out = capsys.readouterr().out
    assert rc == 0
    data = json.loads(out)
    assert "hostname" in data
    assert "cpu" in data and "physical_cores" in data["cpu"]
    assert "memory" in data and "percent" in data["memory"]
    assert "disk" in data and "percent" in data["disk"]


def test_disk_path_flag_is_reflected_in_output(capsys):
    rc = main(["--json", "--disk-path", "/"])
    data = json.loads(capsys.readouterr().out)
    assert rc == 0
    assert data["disk"]["path"] == "/"
