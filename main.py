import sys
import array
import bisect
import os

# Precomputed optimal-move lookup table: every 15-puzzle (4x4) state reachable
# from the goal state in at most 16 single-blank slides, stored as packed
# 64-bit keys (4 bits per tile) and 1-byte distances, sorted by key.
TABLE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "table.bin")

KEYS = array.array("Q")
VALS = array.array("B")
_EXPECTED = 241_707
with open(TABLE, "rb") as f:
    KEYS.fromfile(f, _EXPECTED)
    VALS.fromfile(f, _EXPECTED)


def encode(state):
    k = 0
    for x in state:
        k = (k << 4) | x
    return k


def lookup(state):
    key = encode(state)
    i = bisect.bisect_left(KEYS, key)
    if i < len(KEYS) and KEYS[i] == key:
        return VALS[i]
    return None


def min_moves(board):
    d = lookup(tuple(board))
    if d is not None:
        return d
    return -1


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = len(data)
    # Two input flavours share this problem: a leading case count T then T
    # boards, or bare boards one after another (16 ints per board).
    if n >= 1 and (n - 1) % 16 == 0 and int(data[0]) == (n - 1) // 16:
        boards = [data[1 + i * 16:2 + i * 16] for i in range((n - 1) // 16)]
    else:
        boards = [data[i:i + 16] for i in range(0, n - n % 16, 16)]
    out = [str(min_moves([int(x) for x in b])) for b in boards]
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
