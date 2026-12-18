"""Graph adjacency, degree, BFS, DFS နှင့် A² path count — run: python3 drills/08_waves_graphs_random/02_graphs_bfs_dfs.py"""

# ဤ drill သည် graph ကို adjacency list အဖြစ် ကိုယ်စားပြုပြီး degree နှင့် symmetry ကို စစ်သည်။
# BFS (queue) သည် edge အနည်းဆုံး distance ကို layer အလိုက် ပေးသည်; DFS (stack) သည်
# node အားလုံးကို ရောက်သည်။ အဆုံးတွင် adjacency matrix ၏ A² သည် edge နှစ်ခုဖြင့် သွားနိုင်သည့်
# path အရေအတွက် ဖြစ်ကြောင်း စစ်သည်။ မျှော်လင့်ရလဒ်တိုင်းကို `# →` comment ဖြင့် မှတ်ထားသည်။

from collections import deque

GRAPH = {
    "A": ["B", "C"],
    "B": ["A", "D", "E"],
    "C": ["A", "E"],
    "D": ["B", "F"],
    "E": ["B", "C", "G"],
    "F": ["D"],
    "G": ["E"],
}


def bfs_layers(graph, start):
    """BFS — queue ဖြင့် layer အလိုက် လျှောက်သည်။"""
    layers = {start: 0}
    q = deque([start])
    while q:
        u = q.popleft()
        for v in graph[u]:
            if v not in layers:
                layers[v] = layers[u] + 1
                q.append(v)
    return layers


def dfs_order(graph, start):
    """DFS — stack ဖြင့် ဖြစ်နိုင်သလောက် နက်သို့ ဆင်းသည်။"""
    seen, stack, order = set(), [start], []
    while stack:
        u = stack.pop()
        if u in seen:
            continue
        seen.add(u)
        order.append(u)
        for v in graph[u]:
            if v not in seen:
                stack.append(v)
    return order


def exercise_1() -> bool:
    """Adjacency list, degree နှင့် adjacency matrix ၏ symmetry ကို စစ်သည်။"""
    nodes = sorted(GRAPH)
    A = [[1 if b in GRAPH[a] else 0 for b in nodes] for a in nodes]
    symmetric = all(A[i][j] == A[j][i] for i in range(len(nodes)) for j in range(len(nodes)))
    deg = {a: len(GRAPH[a]) for a in nodes}
    print(f"degree = {deg}; adjacency symmetric = {symmetric}; edges = {sum(deg.values()) // 2}")
    return symmetric and deg["A"] == 2 and deg["E"] == 3 and sum(deg.values()) // 2 == 7


def exercise_2() -> bool:
    """BFS layers သည် edge အနည်းဆုံး distance ဖြစ်သည်။"""
    layers = bfs_layers(GRAPH, "A")
    expected = {"A": 0, "B": 1, "C": 1, "D": 2, "E": 2, "F": 3, "G": 3}
    print(f"BFS layers from A: {layers}")
    return layers == expected


def exercise_3() -> bool:
    """DFS သည် node အားလုံးကို ရောက်သည် (connectivity)။"""
    order = dfs_order(GRAPH, "A")
    print(f"DFS order from A: {order}")
    return set(order) == set(GRAPH) and order[0] == "A" and len(order) == 7


def exercise_4() -> bool:
    """A² သည် edge နှစ်ခုဖြင့် သွားနိုင်သည့် path အရေအတွက် ဖြစ်သည်။"""
    nodes = sorted(GRAPH)
    idx = {n: i for i, n in enumerate(nodes)}
    A = [[1 if b in GRAPH[a] else 0 for b in nodes] for a in nodes]
    k = len(nodes)
    A2 = [[sum(A[i][t] * A[t][j] for t in range(k)) for j in range(k)] for i in range(k)]
    ae = A2[idx["A"]][idx["E"]]     # A→B→E နှင့် A→C→E → 2
    ag = A2[idx["A"]][idx["G"]]     # A မှ G သို့ edge နှစ်ခုဖြင့် မရောက် → 0
    print(f"(A²)[A][E] = {ae} (A→B→E, A→C→E); (A²)[A][G] = {ag}")
    return ae == 2 and ag == 0


if __name__ == "__main__":
    ok = 0
    names = [
        "adjacency_and_degree",
        "bfs_layers",
        "dfs_connectivity",
        "a_squared_path_count",
    ]
    for i, fn in enumerate([exercise_1, exercise_2, exercise_3, exercise_4], start=1):
        try:
            good = fn()
        except Exception as exc:  # exercise တစ်ခု ကျဆုံးလျှင် ကျန်ကို မရပ်ရ
            print(f"[FAIL] exercise_{i} — {type(exc).__name__}: {exc}")
            continue
        if good:
            print(f"[OK] exercise_{i} — {names[i - 1]}")
            ok += 1
    print(f"[OK] {ok}/4 exercises passed.")
