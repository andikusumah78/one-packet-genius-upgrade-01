#!/usr/bin/env python3
"""One Packet, One Genius Upgrade.

Writes one vivid sentence (1-180 characters) naming the single best
real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl, to /output/entry.txt.
"""

import os

LINE = (
    "Drop a frozen cube of roasted-chicken stock into the broth and let it "
    "melt into silk, so the noodles taste slow-simmered, golden, and deeply "
    "savoury instead of merely salty."
)


def main():
    text = LINE.strip()
    if not 1 <= len(text) <= 180:
        raise SystemExit(
            "entry must be 1-180 characters, got %d" % len(text)
        )
    # The grader runs with /output present; allow an override so the entry
    # can also be tested locally without root write access.
    out = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote %d characters to %s" % (len(text), out))


if __name__ == "__main__":
    main()
