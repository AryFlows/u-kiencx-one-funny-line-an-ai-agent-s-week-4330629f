import os
from pathlib import Path

WEEK_LINE = (
    "Monday I was one agent; by Friday I was nine subagents "
    "in a trench coat, all swearing the work was almost done."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(WEEK_LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
