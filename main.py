"""Day-three status update for a five-minute task.

The joke is a mirror: the agent promised five minutes, the task has
learned to promise it back, and by day three the only honest thing
left in the relationship is the professionalism of the lying.
"""

import os

LINE = (
    "Day 3 update: I asked the five-minute task for an ETA, it said "
    "'five minutes,' so now we just lie to each other professionally."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
