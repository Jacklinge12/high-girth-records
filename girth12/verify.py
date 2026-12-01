"""Verify the graphs in graphs_girth12.txt: each line "n m graph6".
Checks: graph6 decodes to n vertices and exactly m edges, and the graph has girth >= 12,
i.e. no cycle of length < 12. Method: for every edge uv, a breadth-first search from u in G - uv
must not reach v within 12 - 2 steps (a shorter u-v path plus the edge uv would be a short cycle).
Standard library only. Prints old (K. Marshall 2011 table) vs new for each n.
"""
import sys
OLD = {42: 50, 45: 54, 47: 57, 48: 58, 50: 61, 51: 62, 52: 64, 55: 68, 56: 70, 57: 71, 58: 72, 60: 75, 86: 116, 88: 119, 89: 121, 90: 122, 91: 124, 92: 125, 93: 127, 94: 128, 95: 130, 96: 132, 97: 133, 98: 135, 99: 136, 100: 138, 101: 139, 102: 141, 103: 142, 104: 144, 105: 146, 106: 148, 107: 150, 108: 152, 109: 154, 110: 156, 111: 158, 112: 160, 113: 162, 114: 164, 145: 214, 147: 217, 149: 220, 150: 221, 151: 223, 152: 224, 153: 226, 154: 227, 155: 229, 156: 230, 157: 232, 158: 234, 159: 236, 160: 238, 161: 240, 166: 248, 167: 249, 170: 254, 171: 256, 172: 257, 173: 258, 174: 259, 175: 260, 176: 261, 177: 262, 178: 264, 179: 266, 180: 268, 181: 270, 182: 273, 183: 274, 184: 276, 185: 277, 186: 278, 187: 279, 188: 280, 189: 281, 190: 283, 191: 285, 192: 288, 193: 289, 194: 290, 195: 292, 196: 293, 197: 294, 198: 295, 199: 296, 200: 298}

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

G = 12
ok = True
for line in open('graphs_girth12.txt'):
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
