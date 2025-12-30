import os
import subprocess

def test_trim_creates_output(tmp_path):
    input_gpx = "examples/input.gpx"
    output_gpx = tmp_path / "out.gpx"

    result = subprocess.run(
        [
            "python",
            "trim_gpx.py",
            "--input", input_gpx,
            "--start-km", "1",
            "--end-km", "3",
            "--output", str(output_gpx)
        ],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0
    assert output_gpx.exists()
    assert os.path.getsize(output_gpx) > 0
