"""Verify the graphs in graphs_girth11.txt: each line "n m graph6".
Checks: graph6 decodes to n vertices and exactly m edges, and the graph has girth >= 11,
i.e. no cycle of length < 11. Method: for every edge uv, a breadth-first search from u in G - uv
must not reach v within 11 - 2 steps (a shorter u-v path plus the edge uv would be a short cycle).
Standard library only. Prints old (K. Marshall 2011 table) vs new for each n.
"""
import sys
OLD = {37: 44, 39: 47, 41: 50, 44: 54, 46: 57, 52: 66, 53: 67, 57: 73, 58: 75, 59: 76, 67: 88, 71: 94, 72: 96, 73: 97, 75: 100, 77: 103, 82: 111, 84: 114, 86: 117, 139: 208, 143: 214, 145: 217, 146: 219, 147: 220, 148: 222, 149: 223, 150: 225, 151: 226, 153: 229, 155: 232, 156: 234, 159: 239, 160: 240, 161: 242, 162: 244, 163: 245, 164: 247, 165: 248, 166: 250, 167: 251, 168: 253, 169: 255, 170: 256, 171: 258, 172: 259, 173: 261, 174: 262, 175: 264, 176: 266, 177: 267, 178: 269, 179: 270, 180: 272, 181: 273, 182: 275, 183: 276, 184: 278, 185: 279, 186: 281, 187: 282, 188: 284, 189: 285, 190: 287, 191: 289, 192: 291, 193: 292, 194: 294, 195: 295, 196: 297, 197: 298, 198: 300, 199: 302, 200: 303}

def g6decode(s):
    d = [ord(c) - 63 for c in s.strip()]
    if d[0] < 63: n, p = d[0], 1
    else: n, p = (d[1] << 12) | (d[2] << 6) | d[3], 4
    bits = [(x >> k) & 1 for x in d[p:] for k in range(5, -1, -1)]
    E = []; i = 0
    for j in range(1, n):
        for a in range(j):
            if bits[i]: E.append((a, j))
            i += 1
    return n, E

def short_cycle_through_edge(adj, u, v, limit):
    # is there a u-v path of length <= limit avoiding edge uv?
    dist = {u: 0}; frontier = [u]
    for d in range(1, limit + 1):
        nxt = []
        for x in frontier:
            for y in adj[x]:
                if (x == u and y == v) or (x == v and y == u): continue
                if y not in dist:
                    if y == v: return True
                    dist[y] = d; nxt.append(y)
        frontier = nxt
    return False

G = 11
ok = True
for line in open('graphs_girth11.txt'):
    if line.startswith('#') or not line.strip(): continue
    n, m, s = line.split(); n = int(n); m = int(m)
    nn, E = g6decode(s)
    assert nn == n, (n, nn)
    assert len(E) == m, (n, m, len(E))
    adj = [set() for _ in range(n)]
    for a, b in E: adj[a].add(b); adj[b].add(a)
    bad = any(short_cycle_through_edge(adj, a, b, G - 2) for a, b in E)
    status = 'OK' if not bad else 'FAIL'
    ok &= not bad
    print(f'n={n}: {m} edges, girth>={G}: {status}   (previous best known {OLD[n]}, +{m - OLD[n]})')
print('ALL OK' if ok else 'SOME FAILED')
