"""Verify the graphs in graphs_girth9.txt: each line "n m graph6".
Checks: graph6 decodes to n vertices and exactly m edges, and the graph has girth >= 9,
i.e. no cycle of length < 9. Method: for every edge uv, a breadth-first search from u in G - uv
must not reach v within 9 - 2 steps (a shorter u-v path plus the edge uv would be a short cycle).
Standard library only. Prints old (K. Marshall 2011 table) vs new for each n.
"""
import sys
OLD = {61: 91, 66: 100, 68: 103, 69: 105, 70: 107, 71: 108, 72: 110, 73: 112, 74: 114, 75: 115, 76: 117, 77: 118, 78: 120, 79: 122, 80: 124, 81: 125, 82: 127, 83: 129, 84: 131, 85: 133, 86: 134, 87: 136, 88: 138, 89: 140, 90: 141, 91: 143, 92: 145, 93: 147, 94: 149, 95: 151, 96: 153, 97: 155, 98: 157, 99: 159, 100: 161, 104: 168, 105: 170, 106: 172, 107: 173, 108: 175, 109: 177, 110: 179, 111: 181, 112: 183, 115: 188, 116: 190, 117: 192, 118: 194, 119: 196, 120: 198, 121: 200, 122: 202, 123: 204, 124: 206, 125: 208, 126: 210, 128: 213, 129: 215, 130: 217, 131: 219, 132: 221, 133: 223, 134: 225, 135: 227, 136: 229, 137: 231, 138: 233, 139: 235, 140: 237, 141: 239, 142: 241, 143: 243, 144: 245, 145: 247, 146: 249, 147: 251, 148: 253, 149: 255, 150: 257, 151: 259, 152: 261, 153: 263, 154: 265, 155: 267, 156: 269, 157: 272, 158: 274, 159: 275, 160: 277, 161: 279, 162: 281, 163: 283, 164: 285, 165: 287, 166: 289, 167: 291, 168: 293, 169: 295, 170: 297, 171: 299, 172: 301, 173: 303, 174: 305, 175: 307, 176: 309, 177: 311, 178: 313, 179: 315, 180: 317, 181: 319, 182: 321, 183: 323, 184: 325, 185: 327, 186: 329, 187: 331, 188: 333, 189: 335, 190: 337, 191: 339, 192: 341, 193: 343, 194: 345, 195: 347, 196: 349, 197: 351, 198: 353, 199: 355, 200: 357}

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

G = 9
ok = True
for line in open('graphs_girth9.txt'):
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
