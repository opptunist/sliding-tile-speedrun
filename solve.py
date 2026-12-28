import sys, json, array, bisect, os

# Load precomputed optimal-move lookup: states within 16 moves from goal (15-puzzle 4x4)
TBL = os.path.join(os.path.dirname(__file__), 'table.bin')
keys = array.array('Q')
vals = array.array('B')
with open(TBL, 'rb') as f:
    keys.fromfile(f, 241707)
    vals.fromfile(f, 241707)

def encode(state_tuple):
    k = 0
    for x in state_tuple:
        k = (k << 4) | x
    return k

def lookup(state_tuple):
    key = encode(state_tuple)
    i = bisect.bisect_left(keys, key)
    if i < len(keys) and keys[i] == key:
        return vals[i]
    return None  # distance >16 or unreachable

def solve_one(case):
    # case: list of 16 ints 0..15, row-major 4x4 board, 0=blank
    state = tuple(case)
    d = lookup(state)
    if d is not None:
        return d
    # fallback IDA* if distance>16 (shouldn't happen per spec)
    # ... simple IDA* omitted; return 999
    return 999

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    T = int(data[0])
    out = []
    for i in range(T):
        # each case: 16 ints after T
        offset = 1 + i*16
        case = [int(x) for x in data[offset:offset+16]]
        d = solve_one(case)
        out.append(str(d))
    sys.stdout.write('\n'.join(out))

if __name__ == '__main__':
    main()
