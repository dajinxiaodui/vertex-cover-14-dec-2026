#!/usr/bin/env python3
"""Exact minimum vertex cover size for a batch of graphs (N <= 40).

Minimum vertex cover = N - maximum independent set (alpha).  Each graph is
split into connected components; every component is solved exactly by one
of two bitmask branch-and-bound searches, chosen by its shape:

* sparse, leafy components: branch-and-reduce for alpha directly -- every
  vertex of degree <= 1 joins the independent set (always safe), otherwise
  branch include/exclude on a maximum-degree vertex;
* all other components: alpha(G) = omega(complement of G), solved as a
  maximum-clique search with a greedy-colouring bound (Tomita-style),
  seeded by a greedy clique and pruned by k-core reduction (a vertex that
  could sit in a clique beating the incumbent needs that many neighbours).

Reads /input/<id>.in (or $MAKEFUN_INPUT_DIR), writes /output/<id>.out
(or $MAKEFUN_OUTPUT_DIR).  Standard library only.
"""
import os

BIT = [1 << i for i in range(40)]


def alpha_mis(adj, verts):
    """Maximum independent set size in `verts` (sparse/leafy graphs)."""
    best = 0

    def rec(remaining, taken):
        nonlocal best
        while remaining:
            m = remaining
            leaf = -1
            while m:
                lsb = m & -m
                v = lsb.bit_length() - 1
                if (adj[v] & remaining).bit_count() <= 1:
                    leaf = v
                    break
                m ^= lsb
            if leaf < 0:
                break
            taken += 1
            remaining &= ~(adj[leaf] | BIT[leaf])
        if not remaining:
            if taken > best:
                best = taken
            return
        if taken + remaining.bit_count() <= best:
            return
        m = remaining
        v_best, d_best = -1, -1
        while m:
            lsb = m & -m
            v = lsb.bit_length() - 1
            d = (adj[v] & remaining).bit_count()
            if d > d_best:
                v_best, d_best = v, d
            m ^= lsb
        rec(remaining & ~(adj[v_best] | BIT[v_best]), taken + 1)
        rec(remaining & ~BIT[v_best], taken)

    rec(verts, 0)
    return best


def alpha_clique(adj, verts, n):
    """Maximum independent set size in `verts` via max clique on complement."""
    hadj = [verts & ~adj[v] & ~BIT[v] for v in range(n)]
    # Greedy clique in the complement (= greedy independent set) for a bound.
    best = 0
    p = verts
    while p:
        m = p
        v_best, d_best = -1, -1
        while m:
            lsb = m & -m
            v = lsb.bit_length() - 1
            d = (hadj[v] & p).bit_count()
            if d > d_best:
                v_best, d_best = v, d
            m ^= lsb
        best += 1
        p &= hadj[v_best]
    # k-core prune: beating `best` needs a vertex of complement-degree
    # at least `best` inside the remaining candidate set.
    p = verts
    changed = True
    while changed:
        changed = False
        m = p
        while m:
            lsb = m & -m
            v = lsb.bit_length() - 1
            if (hadj[v] & p).bit_count() < best:
                p &= ~lsb
                changed = True
            m ^= lsb
    if not p:
        return best

    def expand(depth, cand):
        nonlocal best
        # Greedy colouring of cand in the complement graph: colour classes
        # are independent sets there, so depth + colour bounds any clique
        # extending the current one through that vertex.  Vertex and colour
        # are packed into one int (v | colour << 6) to keep the hot loop to
        # a single list append per vertex.
        order = []
        append = order.append
        rest = cand
        color = 0
        while rest:
            color += 1
            avail = rest
            cls = 0
            packed_color = color << 6
            while avail:
                lsb = avail & -avail
                v = lsb.bit_length() - 1
                append(v | packed_color)
                cls |= lsb
                avail &= ~(lsb | hadj[v])
            rest &= ~cls
        for i in range(len(order) - 1, -1, -1):
            x = order[i]
            if depth + (x >> 6) <= best:
                return
            v = x & 63
            new_cand = cand & hadj[v]
            if new_cand:
                expand(depth + 1, new_cand)
            elif depth + 1 > best:
                best = depth + 1
            cand &= ~BIT[v]

    expand(0, p)
    return best


def cover_size(adj, n):
    """Exact minimum vertex cover size of one graph given by bitmask rows."""
    if n == 0:
        return 0
    full = (1 << n) - 1
    alpha = 0
    remaining = full
    while remaining:
        # One connected component, by bitmask frontier expansion.
        seed = remaining & -remaining
        comp = seed
        frontier = seed
        deg_sum = 0
        min_deg = n
        while frontier:
            nb = 0
            m = frontier
            while m:
                lsb = m & -m
                v = lsb.bit_length() - 1
                row = adj[v]
                nb |= row
                d = row.bit_count()
                deg_sum += d
                if d < min_deg:
                    min_deg = d
                m ^= lsb
            frontier = nb & remaining & ~comp
            comp |= frontier
        remaining &= ~comp
        k = comp.bit_count()
        if k == 1:
            alpha += 1
            continue
        # Sparse components with leaves collapse under degree-<=1
        # reduction; everything else goes to the colouring search.
        if min_deg <= 2 and deg_sum <= 9 * k // 2:
            alpha += alpha_mis(adj, comp)
        else:
            alpha += alpha_clique(adj, comp, n)
    return n - alpha


def solve(data):
    # Token-to-int via a lookup table beats int() on large batches; the
    # table covers every value the rules allow (T, N, M <= 1560, vertex
    # numbers < 40), with int() as fallback for anything larger.
    if len(data) > 24576:
        table = {str(i).encode(): i for i in range(1561)}
        try:
            nums = list(map(table.__getitem__, data.split()))
        except KeyError:
            nums = list(map(int, data.split()))
    else:
        nums = list(map(int, data.split()))
    if not nums:
        return ""
    t = nums[0]
    i = 1
    out = []
    bit = BIT
    for _ in range(t):
        n, m = nums[i], nums[i + 1]
        i += 2
        adj = [0] * n
        seg = nums[i:i + 2 * m]
        i += 2 * m
        for u, v in zip(seg[::2], seg[1::2]):
            adj[u] |= bit[v]
            adj[v] |= bit[u]
        out.append(str(cover_size(adj, n)))
    return "\n".join(out) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = next(f for f in os.listdir(in_dir) if f.endswith(".in"))
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write(solve(data))


if __name__ == "__main__":
    main()
