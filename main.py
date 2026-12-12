"""Write one loading screen tip for real life to /output/entry.txt.

Deterministic, standard library only. The grader runs this from a
read-only working directory, so the only file written is the entry
file inside the output directory.
"""

import os

ENTRY = (
    "Tip: label your twice-weekly fern and monthly cactus before "
    "vacation, because a helpful neighbor will ignore the fern and "
    "lovingly drown the cactus."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    # Brief caps: one sentence, at most 25 words, gate 1-160 characters.
    # 148 characters / 23 words keeps the measured twice-weekly vs
    # monthly contrast that makes the neighbor's mistake land.
    assert len(ENTRY.split()) == 23, len(ENTRY.split())
    assert ENTRY.count(".") == 1 and ENTRY.endswith("cactus."), ENTRY
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if os.path.isdir(output_dir):
        target = os.path.join(output_dir, "entry.txt")
    else:
        target = "entry.txt"
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(target, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
