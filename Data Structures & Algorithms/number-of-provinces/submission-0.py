class Solution:
    def findCircleNum(self, con: List[List[int]]) -> int:
        ct = 0
        v = set()

        for n in range(len(con)):
            if n not in v:
                ct+=1
                self.dfs(con, n, v)

        return ct

    def dfs(self, g, n, v):
        v.add(n)
        for ne in range(len(g)):
            if g[n][ne] == 1 and ne not in v:
                self.dfs(g, ne, v)
