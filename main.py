"""ETH Tomorrow price call entry.

Writes the single sharpest call for the next trading day to
$MAKEFUN_OUTPUT_DIR/entry.txt. The call commits to one direction
(down), names one key catalyst (15 straight days of ETH ETF
outflows draining demand), and gives one exact invalidation level
(a close above $1,465).
"""

import os

TEXT = "ETH slides below $1,400 tomorrow as 15 straight days of ETF outflows drain demand; invalidated if ETH closes above $1,465."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")

if __name__ == "__main__":
    main()
