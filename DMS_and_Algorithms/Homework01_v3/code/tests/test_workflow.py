import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from data import make_hypotheses


@pytest.mark.parametrize("exists", [False, True])
def test_empty_input_preserves_csv(tmp_path, monkeypatch, capsys, exists):
    root = tmp_path / "corpus"
    if exists:
        root.mkdir()
    out = tmp_path / "hypotheses.csv"
    out.write_bytes(b"id,ref\n1,hello\n")
    monkeypatch.setattr(sys, "argv", ["make_hypotheses", "--root", str(root), "--out", str(out)])
    with pytest.raises(SystemExit) as exc:
        make_hypotheses.main()
    assert exc.value.code == 2
    assert "--root" in capsys.readouterr().err
    assert out.read_bytes() == b"id,ref\n1,hello\n"


@pytest.mark.skipif(not shutil.which("make"), reason="Cần GNU Make")
def test_parallel_build_and_standalone_report(tmp_path):
    shutil.copy(Path(__file__).parents[2] / "Makefile", tmp_path)
    # Simulate expensive steps while retaining the actual dependency graph.
    with (tmp_path / "Makefile").open("a") as f:
        f.write("""
data:
\t@echo data >> steps
test:
\t@echo test >> steps
experiments:
\t@sleep 0.1 && echo experiments >> steps
report:
\t@echo report >> steps
""")
    csv = tmp_path / "code/data/hypotheses.csv"
    csv.parent.mkdir(parents=True)
    csv.touch()
    for target, expected in [("report", ["report"]), ("all", ["data", "test", "experiments", "report"])]:
        subprocess.run(["make", "-j4", target], cwd=tmp_path, check=True)
        steps = tmp_path / "steps"
        assert steps.read_text().splitlines() == expected
        steps.unlink()


def test_atomic_csv(tmp_path):
    out = tmp_path / "data.csv"
    out.write_bytes(b"original")
    row = dict(id="1", speaker="a", ref_raw="Hi", hyp_tiny_raw="Hi", hyp_base_raw="Hi")

    def normalize(text):
        if text == "fail":
            raise OSError("simulated failure")
        return text.lower()

    with pytest.raises(OSError):
        make_hypotheses.write_hypotheses(out, [row, dict(row, ref_raw="fail")], normalize)
    assert out.read_bytes() == b"original"
    assert list(tmp_path.iterdir()) == [out]
    make_hypotheses.write_hypotheses(out, [row], normalize)
    assert out.read_text().splitlines()[1] == "1,a,hi,hi,hi,Hi,Hi,Hi"


@pytest.mark.skipif(not shutil.which("make"), reason="Cần GNU Make")
def test_extraction_retry(tmp_path, monkeypatch):
    import os
    shutil.copy(Path(__file__).parents[2] / "Makefile", tmp_path)
    monkeypatch.setenv("PATH", str(tmp_path) + os.pathsep + os.environ["PATH"])
    for name, script in [("curl", "exit 0"), ("tar", "mkdir -p code/data/raw/LibriSpeech/test-clean\ntest -f ready")]:
        tool = tmp_path / name
        tool.write_text("#!/bin/sh\n" + script + "\n")
        tool.chmod(0o755)
    marker = "code/data/raw/LibriSpeech/test-clean/.complete"
    assert subprocess.run(["make", marker], cwd=tmp_path).returncode != 0
    assert not (tmp_path / marker).exists()
    (tmp_path / "ready").touch()
    subprocess.run(["make", marker], cwd=tmp_path, check=True)
    assert (tmp_path / marker).is_file()


def test_trace_is_optional():
    from backtracking.subset_sum import backtrack_plain, backtrack_pruned

    class NoFormat(int):
        def __format__(self, spec):
            raise AssertionError("formatted while trace disabled")

    for solver in (backtrack_plain, backtrack_pruned):
        silent = solver([NoFormat(5), NoFormat(2)], 2)
        verbose = solver([5, 2], 2, keep_trace=True)
        assert not silent.trace
        assert any("tìm được nghiệm" in line for line in verbose.trace)
        assert silent.nodes == verbose.nodes
        assert silent.solutions == verbose.solutions == [(0, 1)]
