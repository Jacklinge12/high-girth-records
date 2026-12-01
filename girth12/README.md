# New lower bounds for ex(n; {C3,…,C11}) (graphs of girth ≥ 12), 42 ≤ n ≤ 200

**Problem.** ex(n; {C3,…,C11}) is the largest number of edges in a graph on n vertices with no cycle of length at most 11, i.e. girth at least 12. Exact values are known only for small n (Tang–Lin–Balbuena–Miller 2009; Marshall 2011). For larger n only lower bounds from explicit graphs are known.

**Previous best known values.** K. Marshall, *Extremal networks and connectivity*, PhD thesis, University of Newcastle (Australia), 2011, Appendix B, Table B.8, "ex(n;11)" for n ≤ 200. It gives lower and upper bounds, and we compare against the lower bound. Thesis: <https://openresearch.newcastle.edu.au/articles/thesis/Extremal_networks_and_connectivity/29001785>. We found no later table; searches were done in December 2026.

**New bounds.** For each of the 88 orders n listed below we give an explicit graph of girth exactly 12 with more edges than the previous lower bound. Orders not listed were only matched, or not reached, by our search.

| n | old | new | | n | old | new | | n | old | new |
|---|---|---|---|---|---|---|---|---|---|---|
| 42 | 50 | **51** | | 105 | 146 | **148** | | 173 | 258 | **262** |
| 45 | 54 | **55** | | 106 | 148 | **150** | | 174 | 259 | **264** |
| 47 | 57 | **58** | | 107 | 150 | **152** | | 175 | 260 | **266** |
| 48 | 58 | **59** | | 108 | 152 | **154** | | 176 | 261 | **268** |
| 50 | 61 | **62** | | 109 | 154 | **156** | | 177 | 262 | **270** |
| 51 | 62 | **63** | | 110 | 156 | **157** | | 178 | 264 | **273** |
| 52 | 64 | **65** | | 111 | 158 | **159** | | 179 | 266 | **274** |
| 55 | 68 | **70** | | 112 | 160 | **161** | | 180 | 268 | **275** |
| 56 | 70 | **71** | | 113 | 162 | **163** | | 181 | 270 | **277** |
| 57 | 71 | **72** | | 114 | 164 | **165** | | 182 | 273 | **278** |
| 58 | 72 | **73** | | 145 | 214 | **215** | | 183 | 274 | **279** |
| 60 | 75 | **76** | | 147 | 217 | **218** | | 184 | 276 | **281** |
| 86 | 116 | **117** | | 149 | 220 | **223** | | 185 | 277 | **283** |
| 88 | 119 | **120** | | 150 | 221 | **225** | | 186 | 278 | **284** |
| 89 | 121 | **122** | | 151 | 223 | **226** | | 187 | 279 | **287** |
| 90 | 122 | **123** | | 152 | 224 | **227** | | 188 | 280 | **288** |
| 91 | 124 | **125** | | 153 | 226 | **228** | | 189 | 281 | **290** |
| 92 | 125 | **126** | | 154 | 227 | **229** | | 190 | 283 | **292** |
| 93 | 127 | **128** | | 155 | 229 | **232** | | 191 | 285 | **293** |
| 94 | 128 | **130** | | 156 | 230 | **233** | | 192 | 288 | **294** |
| 95 | 130 | **132** | | 157 | 232 | **235** | | 193 | 289 | **296** |
| 96 | 132 | **133** | | 158 | 234 | **237** | | 194 | 290 | **297** |
| 97 | 133 | **135** | | 159 | 236 | **238** | | 195 | 292 | **298** |
| 98 | 135 | **136** | | 160 | 238 | **239** | | 196 | 293 | **299** |
| 99 | 136 | **138** | | 161 | 240 | **241** | | 197 | 294 | **302** |
| 100 | 138 | **140** | | 166 | 248 | **249** | | 198 | 295 | **304** |
| 101 | 139 | **142** | | 167 | 249 | **250** | | 199 | 296 | **306** |
| 102 | 141 | **144** | | 170 | 254 | **255** | | 200 | 298 | **307** |
| 103 | 142 | **145** | | 171 | 256 | **258** | |  | |  |
| 104 | 144 | **147** | | 172 | 257 | **260** | |  | |  |

## Files
- `graphs_girth12.txt`: one graph per line, in the format `n m graph6`.
- `verify.py`: uses the standard library only. For each graph it checks that there are n vertices and exactly m edges. It also checks that for every edge uv there is no other u–v path of length ≤ 10, so there is no cycle of length ≤ 11.

## How they were found
These came from a computer search run by an AI coding agent (Claude). The search is an "up-run" starting from the cycle C12. It repeats three steps:
- add a vertex joined to a largest set of vertices that are pairwise at distance ≥ 10 (found by exact maximum clique);
- run a local search that re-inserts random vertices the same way;
- greedily add every edge joining two vertices at distance ≥ 11.

It keeps the best graph for each order. The graphs were verified by a breadth-first-search girth computation (every girth is exactly 12) and independently by `verify.py`.
