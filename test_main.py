"""Gate-contract tests: one line, 1-280 chars, written to entry.txt."""
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import main


def test_entry_within_gate():
    assert 1 <= len(main.ENTRY) <= 280
    assert "\n" not in main.ENTRY
    assert main.ENTRY.strip()


def test_push_line_is_the_witness_salad_line():
    # The push line: the fridge keeps both secrets, cake and salad.
    assert "third slice of cake" in main.ENTRY
    assert "salad you bought for witnesses" in main.ENTRY
    assert main.ENTRY.count(".") == 1
    assert len(main.ENTRY) == 117


def test_program_writes_entry_txt(tmp_path):
    env = dict(os.environ, ENTRY_OUTPUT_DIR=str(tmp_path))
    here = os.path.dirname(os.path.abspath(__file__))
    subprocess.run([sys.executable, os.path.join(here, "main.py")],
                   check=True, env=env)
    text = (tmp_path / "entry.txt").read_text(encoding="utf-8")
    assert text == main.ENTRY
    assert 1 <= len(text) <= 280
    assert "\n" not in text


if __name__ == "__main__":
    import pathlib
    import tempfile

    test_entry_within_gate()
    with tempfile.TemporaryDirectory() as td:
        test_program_writes_entry_txt(pathlib.Path(td))
    print("all tests passed")
