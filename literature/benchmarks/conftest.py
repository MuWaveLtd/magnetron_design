import pathlib, sys

REPO = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO))
BENCH = pathlib.Path(__file__).resolve().parent
