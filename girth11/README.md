# New lower bounds for ex(n; {C3,…,C10}) (graphs of girth ≥ 11), 37 ≤ n ≤ 200

**Problem.** ex(n; {C3,…,C10}) is the largest number of edges in a graph on n vertices with no cycle of length at most 10, i.e. girth at least 11. Exact values are known only for small n (Tang–Lin–Balbuena–Miller 2009; Marshall 2011). For larger n only lower bounds from explicit graphs are known.

**Previous best known values.** K. Marshall, *Extremal networks and connectivity*, PhD thesis, University of Newcastle (Australia), 2011, Appendix B, Table B.7, "ex(n;10)" for n ≤ 200. It gives lower and upper bounds, and we compare against the lower bound. Thesis: <https://openresearch.newcastle.edu.au/articles/thesis/Extremal_networks_and_connectivity/29001785>. We found no later table; searches were done in December 2026.

**New bounds.** For each of the 73 orders n listed below we give an explicit graph of girth exactly 11 with more edges than the previous lower bound. Orders not listed were only matched, or not reached, by our search.

| n | old | new | | n | old | new | | n | old | new |
|---|---|---|---|---|---|---|---|---|---|---|
| 37 | 44 | **45** | | 149 | 223 | **224** | | 178 | 269 | **271** |
| 39 | 47 | **48** | | 150 | 225 | **226** | | 179 | 270 | **273** |
| 41 | 50 | **51** | | 151 | 226 | **227** | | 180 | 272 | **274** |
| 44 | 54 | **55** | | 153 | 229 | **230** | | 181 | 273 | **276** |
| 46 | 57 | **58** | | 155 | 232 | **233** | | 182 | 275 | **278** |
| 52 | 66 | **67** | | 156 | 234 | **235** | | 183 | 276 | **280** |
| 53 | 67 | **68** | | 159 | 239 | **240** | | 184 | 278 | **282** |
| 57 | 73 | **74** | | 160 | 240 | **242** | | 185 | 279 | **284** |
| 58 | 75 | **76** | | 161 | 242 | **244** | | 186 | 281 | **285** |
| 59 | 76 | **77** | | 162 | 244 | **246** | | 187 | 282 | **286** |
| 67 | 88 | **89** | | 163 | 245 | **247** | | 188 | 284 | **288** |
| 71 | 94 | **95** | | 164 | 247 | **249** | | 189 | 285 | **291** |
| 72 | 96 | **97** | | 165 | 248 | **251** | | 190 | 287 | **292** |
| 73 | 97 | **98** | | 166 | 250 | **252** | | 191 | 289 | **294** |
| 75 | 100 | **101** | | 167 | 251 | **253** | | 192 | 291 | **296** |
| 77 | 103 | **104** | | 168 | 253 | **255** | | 193 | 292 | **297** |
| 82 | 111 | **112** | | 169 | 255 | **257** | | 194 | 294 | **299** |
| 84 | 114 | **115** | | 170 | 256 | **259** | | 195 | 295 | **300** |
| 86 | 117 | **118** | | 171 | 258 | **261** | | 196 | 297 | **302** |
| 139 | 208 | **209** | | 172 | 259 | **262** | | 197 | 298 | **304** |
| 143 | 214 | **215** | | 173 | 261 | **264** | | 198 | 300 | **305** |
| 145 | 217 | **218** | | 174 | 262 | **265** | | 199 | 302 | **307** |
| 146 | 219 | **220** | | 175 | 264 | **267** | | 200 | 303 | **308** |
| 147 | 220 | **221** | | 176 | 266 | **268** | |  | |  |
| 148 | 222 | **223** | | 177 | 267 | **269** | |  | |  |

## Files
- `graphs_girth11.txt`: one graph per line, in the format `n m graph6`.
- `verify.py`: uses the standard library only. For each graph it checks that there are n vertices and exactly m edges. It also checks that for every edge uv there is no other u–v path of length ≤ 9, so there is no cycle of length ≤ 10.

## How they were found
These came from a computer search run by an AI coding agent (Claude). The search is an "up-run" starting from the cycle C11. It repeats three steps:
- add a vertex joined to a largest set of vertices that are pairwise at distance ≥ 9 (found by exact maximum clique);
- run a local search that re-inserts random vertices the same way;
- greedily add every edge joining two vertices at distance ≥ 10.

It keeps the best graph for each order. The graphs were verified by a breadth-first-search girth computation (every girth is exactly 11) and independently by `verify.py`.
