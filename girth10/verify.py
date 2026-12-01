"""Verify the graphs in graphs_girth10.txt: each line "n m graph6".
Checks: graph6 decodes to n vertices and exactly m edges, and the graph has girth >= 10,
i.e. no cycle of length < 10. Method: for every edge uv, a breadth-first search from u in G - uv
must not reach v within 10 - 2 steps (a shorter u-v path plus the edge uv would be a short cycle).
Standard library only. Prints old (K. Marshall 2011 table) vs new for each n.
"""
import sys
OLD = {72: 107, 75: 112, 76: 114, 77: 115, 78: 116, 79: 118, 80: 120, 81: 121, 82: 123, 83: 124, 84: 126, 85: 128, 86: 129, 87: 131, 88: 133, 89: 134, 90: 136, 91: 138, 92: 139, 93: 141, 94: 143, 95: 144, 96: 146, 97: 148, 98: 149, 99: 151, 100: 152, 101: 154, 102: 156, 103: 158, 104: 159, 105: 161, 106: 163, 107: 165, 108: 167, 109: 168, 110: 170, 111: 172, 112: 174, 113: 176, 114: 178, 115: 179, 116: 181, 117: 183, 118: 185, 119: 186, 120: 188, 121: 189, 122: 191, 123: 193, 124: 195, 125: 196, 126: 198, 127: 200, 128: 202, 129: 203, 130: 205, 131: 207, 132: 208, 133: 210, 134: 212, 135: 214, 136: 216, 137: 218, 138: 220, 139: 222, 140: 224, 141: 226, 142: 228, 143: 230, 144: 232, 145: 234, 146: 235, 147: 237, 148: 239, 149: 241, 150: 243, 151: 246, 152: 247, 153: 248, 154: 249, 155: 250, 156: 252, 157: 254, 158: 256, 159: 258, 160: 259, 161: 261, 162: 263, 163: 265, 164: 267, 165: 269, 166: 271, 167: 273, 168: 275, 169: 277, 170: 279, 171: 281, 172: 283, 173: 285, 174: 287, 175: 289, 176: 291, 177: 293, 178: 295, 179: 297, 180: 299, 181: 301, 182: 303, 183: 305, 184: 307, 185: 308, 186: 310, 187: 312, 188: 314, 189: 316, 190: 318, 191: 320, 192: 322, 193: 324, 194: 326, 195: 328, 196: 330, 197: 332, 198: 334, 199: 336, 200: 338}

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

G = 10
ok = True
for line in open('graphs_girth10.txt'):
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
