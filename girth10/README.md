# New lower bounds for ex(n; {C3,…,C9}) (graphs of girth ≥ 10), 72 ≤ n ≤ 200

**Problem.** ex(n; {C3,…,C9}) is the largest number of edges in a graph on n vertices with no cycle of length at most 9, i.e. girth at least 10. Exact values are known only for small n. Afzaly–McKay give exact values up to n = 62 and lower bounds for n = 63, 64 at <https://users.cecs.anu.edu.au/~bdm/data/extremal.html>. For larger n only lower bounds from explicit graphs are known.

**Previous best known values.** K. Marshall, *Extremal networks and connectivity*, PhD thesis, University of Newcastle (Australia), 2011, Appendix B, Table B.6, "ex(n;9)" for n ≤ 200. It compiles earlier constructions (Abajo–Diánez and others) and Marshall's GAP-algorithm bounds. Thesis: <https://openresearch.newcastle.edu.au/articles/thesis/Extremal_networks_and_connectivity/29001785>. We found no later table; searches were done in December 2026.

**New bounds.** For each n listed below we give an explicit graph of girth exactly 10 with more edges than the previous lower bound. For n = 65, 66, 67, 68, 69, 70, 71, 73, 74 our search only matched the table.

| n | old | new | | n | old | new | | n | old | new |
|---|---|---|---|---|---|---|---|---|---|---|
| 72 | 107 | **108** | | 117 | 183 | **188** | | 160 | 259 | **269** |
| 75 | 112 | **113** | | 118 | 185 | **189** | | 161 | 261 | **271** |
| 76 | 114 | **115** | | 119 | 186 | **191** | | 162 | 263 | **273** |
| 77 | 115 | **116** | | 120 | 188 | **194** | | 163 | 265 | **275** |
| 78 | 116 | **118** | | 121 | 189 | **196** | | 164 | 267 | **276** |
| 79 | 118 | **119** | | 122 | 191 | **198** | | 165 | 269 | **279** |
| 80 | 120 | **121** | | 123 | 193 | **200** | | 166 | 271 | **281** |
| 81 | 121 | **123** | | 124 | 195 | **201** | | 167 | 273 | **283** |
| 82 | 123 | **124** | | 125 | 196 | **203** | | 168 | 275 | **284** |
| 83 | 124 | **126** | | 126 | 198 | **205** | | 169 | 277 | **286** |
| 84 | 126 | **129** | | 127 | 200 | **207** | | 170 | 279 | **288** |
| 85 | 128 | **130** | | 128 | 202 | **209** | | 171 | 281 | **290** |
| 86 | 129 | **132** | | 129 | 203 | **211** | | 172 | 283 | **292** |
| 87 | 131 | **134** | | 130 | 205 | **212** | | 173 | 285 | **294** |
| 88 | 133 | **136** | | 131 | 207 | **214** | | 174 | 287 | **296** |
| 89 | 134 | **138** | | 132 | 208 | **216** | | 175 | 289 | **298** |
| 90 | 136 | **140** | | 133 | 210 | **217** | | 176 | 291 | **300** |
| 91 | 138 | **142** | | 134 | 212 | **220** | | 177 | 293 | **302** |
| 92 | 139 | **144** | | 135 | 214 | **222** | | 178 | 295 | **303** |
| 93 | 141 | **146** | | 136 | 216 | **224** | | 179 | 297 | **305** |
| 94 | 143 | **148** | | 137 | 218 | **226** | | 180 | 299 | **307** |
| 95 | 144 | **150** | | 138 | 220 | **228** | | 181 | 301 | **310** |
| 96 | 146 | **153** | | 139 | 222 | **230** | | 182 | 303 | **312** |
| 97 | 148 | **154** | | 140 | 224 | **232** | | 183 | 305 | **314** |
| 98 | 149 | **155** | | 141 | 226 | **233** | | 184 | 307 | **316** |
| 99 | 151 | **157** | | 142 | 228 | **235** | | 185 | 308 | **317** |
| 100 | 152 | **159** | | 143 | 230 | **237** | | 186 | 310 | **319** |
| 101 | 154 | **160** | | 144 | 232 | **239** | | 187 | 312 | **321** |
| 102 | 156 | **162** | | 145 | 234 | **241** | | 188 | 314 | **323** |
| 103 | 158 | **164** | | 146 | 235 | **243** | | 189 | 316 | **326** |
| 104 | 159 | **166** | | 147 | 237 | **245** | | 190 | 318 | **328** |
| 105 | 161 | **168** | | 148 | 239 | **246** | | 191 | 320 | **330** |
| 106 | 163 | **169** | | 149 | 241 | **248** | | 192 | 322 | **332** |
| 107 | 165 | **170** | | 150 | 243 | **250** | | 193 | 324 | **333** |
| 108 | 167 | **171** | | 151 | 246 | **252** | | 194 | 326 | **335** |
| 109 | 168 | **174** | | 152 | 247 | **254** | | 195 | 328 | **337** |
| 110 | 170 | **176** | | 153 | 248 | **255** | | 196 | 330 | **339** |
| 111 | 172 | **177** | | 154 | 249 | **257** | | 197 | 332 | **341** |
| 112 | 174 | **179** | | 155 | 250 | **260** | | 198 | 334 | **343** |
| 113 | 176 | **181** | | 156 | 252 | **262** | | 199 | 336 | **345** |
| 114 | 178 | **183** | | 157 | 254 | **264** | | 200 | 338 | **347** |
| 115 | 179 | **184** | | 158 | 256 | **266** | |  | |  |
| 116 | 181 | **186** | | 159 | 258 | **267** | |  | |  |

## Files
- `graphs_girth10.txt`: one graph per line, in the format `n m graph6`.
- `verify.py`: uses the standard library only. For each graph it checks that there are n vertices and exactly m edges. It also checks that for every edge uv there is no other u–v path of length ≤ 8, so there is no cycle of length ≤ 9.

## How they were found
These came from a computer search run by an AI coding agent (Claude). The search is an "up-run" starting from McKay's 64-vertex graph of girth 10 with 92 edges. It repeats three steps:
- add a vertex joined to a largest set of vertices that are pairwise at distance ≥ 8 (found by exact maximum clique);
- run a local search that re-inserts random vertices the same way;
- greedily add every edge joining two vertices at distance ≥ 9.

It keeps the best graph for each order. The graphs were verified by a breadth-first-search girth computation (every girth is exactly 10) and independently by `verify.py`.
