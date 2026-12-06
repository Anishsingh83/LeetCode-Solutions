class Solution:

  def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
    adj: dict[int, list[int]] = defaultdict(list)
    in_deg: dict[int, int] = defaultdict(int)
    out_deg: dict[int, int] = defaultdict(int)

    for u, v in pairs:
      adj[u].append(v)
      out_deg[u] += 1
      in_deg[v] += 1

    # Find start node for an open Eulerian path; fallback to any active node for a circuit.
    start = next(iter(adj))
    for node in out_deg:
      if out_deg[node] - in_deg[node] == 1:
        start = node
        break

    route: list[list[int]] = []

    def dfs(u: int) -> None:
      while adj[u]:
        v = adj[u].pop()
        dfs(v)
        route.append([u, v])

    dfs(start)
    route.reverse()
    return route