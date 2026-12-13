class Solution:
    def dfs(self, graph, node, v):

        v.add(node)
        for ne in graph[node]:
            if ne not in v:
                self.dfs(graph, ne, v)

    def countComponents(self, n: int, edges: List[List[int]]) -> int:

        graph = [[] for _ in range(n)]

        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)

        v = set()
        ct = 0

        for node in range(n):
            if node not in v:
                ct = ct + 1
                self.dfs(graph, node, v)
        
        return ct

