import os
from _json import make_scanner
from operator import itemgetter


class _Ctx:
    pass


_ctx = _Ctx()
_ctx.object_hook = None
_ctx.parse_int = int
_ctx.parse_float = float
_ctx.parse_constant = int
_ctx.strict = True
_ctx.object_pairs_hook = None
_ctx.memo = {}
_scan = make_scanner(_ctx)
_tr = bytes.maketrans(b' \n', b',,')


def solve(data):
    # The input is only decimal integers separated by single spaces and
    # newlines, so turning both separators into commas makes it a JSON
    # array that the C scanner parses far faster than map(int, split()).
    # The bytes are pure ASCII, so decode('ascii') skips UTF-8 checks.
    nums = _scan('[' + data.translate(_tr)[:-1].decode('ascii') + ']', 0)[0]
    n, m = nums[0], nums[1]
    if n == 1:
        return b'0\n'
    if m < n - 1:
        return b'-1\n'
    # Kruskal: edges as (weight, u, v) tuples built by C zip over strided
    # slices, sorted by weight alone (itemgetter key: int compares only,
    # much faster than tuple compares), then one union-find scan that
    # stops as soon as the tree is complete. Weights are exact Python
    # ints (up to 2^62 - 1, total past 2^63), never floats.
    edges = list(zip(nums[4::3], nums[2::3], nums[3::3]))
    edges.sort(key=itemgetter(0))
    # Union-find with negative sizes: parent[x] < 0 at a root, holding
    # minus the component size; path halving on the way up. Loops
    # (u == v) are skipped outright; repeated edges lose to their
    # lightest copy in the sort.
    parent = [-1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        if u == v:
            continue
        ru = u
        while parent[ru] >= 0:
            p = parent[ru]
            if parent[p] >= 0:
                parent[ru] = parent[p]
            ru = p
        rv = v
        while parent[rv] >= 0:
            p = parent[rv]
            if parent[p] >= 0:
                parent[rv] = parent[p]
            rv = p
        if ru != rv:
            if parent[ru] > parent[rv]:
                ru, rv = rv, ru
            parent[ru] += parent[rv]
            parent[rv] = ru
            total += w
            taken += 1
            if taken == need:
                return str(total).encode() + b'\n'
    return b'-1\n'


def main():
    cid = None
    path = None
    try:
        for nm in os.listdir('/input'):
            if nm.endswith('.in'):
                path = '/input/' + nm
                cid = nm[:-3]
                break
    except OSError:
        pass
    if path is None:
        # Local/sample mode: read stdin, print the answer.
        import sys
        data = sys.stdin.buffer.read()
        if data:
            sys.stdout.buffer.write(solve(data))
        return
    with open(path, 'rb') as f:
        data = f.read()
    outpath = '/output/' + cid + '.out'
    try:
        os.makedirs('/output', exist_ok=True)
        os.chmod('/output', 0o755)
    except OSError:
        pass
    with open(outpath, 'wb') as f:
        f.write(solve(data))
    try:
        # The grader reads outputs as another user: never leave them
        # readable only by owner/group, whatever the sandbox umask is.
        os.chmod(outpath, 0o644)
    except OSError:
        pass


if __name__ == '__main__':
    main()
