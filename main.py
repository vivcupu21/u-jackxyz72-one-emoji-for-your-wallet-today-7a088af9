"""Write exactly one emoji to $MAKEFUN_OUTPUT_DIR/entry.txt.

The bounty asks for a single emoji showing what the entrant's wallet
looks like today. This program writes one codepoint, U+1FA78 DROP OF
BLOOD, and nothing else: no newline, no spaces, no extra bytes.

Stdlib only. No network, no fonts, no Pillow.
"""

import os
import sys

EMOJI = "\U0001fa78"  # 🩸 DROP OF BLOOD — the wallet is bleeding.


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
