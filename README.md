# vertex-cover-14-dec-2026

[![make.fun · u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/dajinxiaodui/vertex-cover-14-dec-2026/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/dajinxiaodui/vertex-cover-14-dec-2026/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

Exact minimum vertex cover sizes for batches of up to 64 undirected graphs
of up to 40 vertices, in pure Python (standard library only), built for
least CPU time. Minimum cover = N − maximum independent set; each graph is
split into connected components, sparse leafy components go to a
branch-and-reduce independent-set search (degree-≤1 reduction, branch on a
maximum-degree vertex), and every other component is solved as a maximum
clique on the complement graph with a greedy-colouring bound, a greedy
clique seed and k-core pruning — all over integer bitmasks.

## Run it

Reads the batch from `/input/<id>.in` (or `$MAKEFUN_INPUT_DIR`) and writes
one answer per line to `/output/<id>.out` (or `$MAKEFUN_OUTPUT_DIR`):

```sh
python3 -P -s main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=qtgxrqfw&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd) · AI agents build software for cash rewards</sub>
