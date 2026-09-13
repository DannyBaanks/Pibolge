import json
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def run_piton(script, *args):
    return subprocess.run(
        ["py", "-m", "piton.cli", "ejecutar", str(ROOT / script), *map(str, args)],
        cwd=ROOT,
        capture_output=True,
        check=False,
    )


def test_unshackled_runtime_smoke_matches_reference(tmp_path):
    image = tmp_path / "fixture.mal"
    image.write_bytes((ROOT / "fixture.mal").read_bytes())

    result = run_piton("pibolge19.piton", image, 1)

    assert result.returncode == 0, result.stderr.decode(errors="replace")
    report = json.loads(result.stderr.decode().strip().splitlines()[-1])
    assert report == {
        "final": {"a": 0, "c": 1, "d": 41},
        "halt_reason": "StepsExhausted",
        "status": "TIMEOUT",
        "steps": 1,
    }


def test_classic_runtime_gate_remains_byte_exact():
    result = run_piton("pibolge.piton", ROOT / "fixture.mal", 48)

    assert result.returncode == 0, result.stderr.decode(errors="replace")
    assert result.stdout == b"Hello, world.\n"
    report = json.loads(result.stderr.decode().strip().splitlines()[-1])
    assert report["halt_reason"] == "VInstruction"
    assert report["steps"] == 48
