# New lower bounds for ex(n; {C3,…,C7}) (graphs of girth ≥ 8), 177 ≤ n ≤ 200

**Problem.** ex(n; {C3,…,C7}) is the largest number of edges in a graph on n vertices with no cycle of length at most 7, i.e. girth at least 8. Exact values are known only for small n. Afzaly–McKay give exact values up to n = 57 and lower bounds for n = 58–60 at <https://users.cecs.anu.edu.au/~bdm/data/extremal.html>. For larger n only lower bounds from explicit graphs are known.

**Previous best known values.** K. Marshall, *Extremal networks and connectivity*, PhD thesis, University of Newcastle (Australia), 2011, Appendix B, Table B.4, "ex(n;7)" for n ≤ 200. It compiles earlier constructions (Abajo–Diánez and others) and Marshall's GAP-algorithm bounds. Thesis: <https://openresearch.newcastle.edu.au/articles/thesis/Extremal_networks_and_connectivity/29001785>. We found no later table; searches were done in December 2026.

**New bounds.** For each n listed below we give an explicit graph of girth exactly 8 with more edges than the previous lower bound. Only n = 177–200 are included here (n = 183 only matched). These are search graphs, not subquadrangle deletions. The search also beat the table at n = 92–154, but those values are at most what simple deletions from the generalized quadrangle W(4) give, so they are left out.

| n | old | new | | n | old | new | | n | old | new |
|---|---|---|---|---|---|---|---|---|---|---|
| 177 | 436 | **437** | | 186 | 453 | **457** | | 194 | 469 | **476** |
| 178 | 438 | **439** | | 187 | 455 | **459** | | 195 | 471 | **478** |
| 179 | 440 | **441** | | 188 | 457 | **462** | | 196 | 473 | **482** |
| 180 | 442 | **443** | | 189 | 459 | **464** | | 197 | 475 | **484** |
| 181 | 444 | **445** | | 190 | 461 | **467** | | 198 | 477 | **486** |
| 182 | 446 | **447** | | 191 | 463 | **470** | | 199 | 479 | **488** |
| 184 | 450 | **451** | | 192 | 465 | **472** | | 200 | 481 | **491** |
| 185 | 452 | **455** | | 193 | 467 | **474** | |  | |  |

## Files
- `graphs_girth8.txt`: one graph per line, in the format `n m graph6`.
- `verify.py`: uses the standard library only. For each graph it checks that there are n vertices and exactly m edges. It also checks that for every edge uv there is no other u–v path of length ≤ 6, so there is no cycle of length ≤ 7.

## How they were found
These came from a computer search run by an AI coding agent (Claude). The search is an "up-run" starting from our 152-vertex girth-8 graph with 357 edges, itself obtained from the incidence graph of the generalized quadrangle W(4) by deleting vertices with local search. It repeats three steps:
- add a vertex joined to a largest set of vertices that are pairwise at distance ≥ 6 (found by exact maximum clique);
- run a local search that re-inserts random vertices the same way;
- greedily add every edge joining two vertices at distance ≥ 7.

It keeps the best graph for each order. The graphs were verified by a breadth-first-search girth computation (every girth is exactly 8) and independently by `verify.py`.
