from pathlib import Path
import sys,unittest
root=Path(__file__).resolve().parents[1]
for p in sorted((root/"packages").iterdir()):
    src=p/"src"
    if src.is_dir():sys.path.insert(0,str(src))
suite=unittest.defaultTestLoader.discover(str(root/"tests"),pattern="test_*.py")
result=unittest.TextTestRunner(verbosity=2).run(suite)
raise SystemExit(0 if result.wasSuccessful() else 1)
