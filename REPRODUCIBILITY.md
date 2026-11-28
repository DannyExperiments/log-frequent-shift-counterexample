# Reproducibility

Run `python3 verification/src/replay.py` with a standard Python 3 installation. Compare with `verification/logs/replay.txt`. The script checks a finite set of exact consequences. The infinite inequalities are in the proof.

Run `python3 -I scripts/verify_repository.py` to confirm the manifest, release hashes and text scan. Build the manuscript using [the TeX workflow](paper/BUILD.md). Extract [the explorer](visualization/construction-explorer.zip) and open its HTML locally.
