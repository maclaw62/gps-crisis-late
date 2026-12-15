"""A late excuse: the GPS kept recalculating, so the driver stayed
to emotionally support it through what looked like a personal crisis.
"""

import os

LINE = (
    "I'm late because my GPS said 'recalculating' so many times "
    "I assumed it was having a personal crisis and stayed to support it."
)


def running_late() -> None:
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target_dir:
        os.makedirs(target_dir, exist_ok=True)
        with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)  # the entry: one line, 126 characters, a GPS in crisis


if __name__ == "__main__":
    running_late()
