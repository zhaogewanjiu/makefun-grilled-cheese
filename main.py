"""One-line recipe for the perfect grilled cheese: mayo crust, two cheeses, lid on.

One line, self-checked against the bounty cap before writing.
"""

import os

LINE = "Mayo the outside of two sourdough slices; fill with 60g grated Gruyere, 40g sharp cheddar, 1 tsp Dijon; cook low 3 min per side under a lid, press once, rest 1 min so the pull survives the cut."
CAP = 200


def write_entry():
    assert len(LINE) == 193, len(LINE)
    assert len(LINE) <= CAP, (len(LINE), CAP)
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    write_entry()
