"""The README example runs as written (show() is skipped: no viewer in tests)."""

import re
from pathlib import Path


def test_readme_example_runs():
    readme = (Path(__file__).resolve().parents[1] / "README.md").read_text()
    section = readme.split("## Example", 1)[1].split("## What's included", 1)[0]
    code = re.search(r"```python\n(.*?)```", section, re.S).group(1)
    code = "\n".join(l for l in code.splitlines() if not l.startswith("show("))
    exec(compile(code, "README example", "exec"), {})
