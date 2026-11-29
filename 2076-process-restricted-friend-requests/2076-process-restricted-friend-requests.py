from typing import List


class DSU:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x: int) -> int:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, a: int, b: int) -> None:
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1


class Solution:
    def friendRequests(
        self, n: int, restrictions: List[List[int]], requests: List[List[int]]
    ) -> List[bool]:
        dsu = DSU(n)
        ans: List[bool] = []

        for u, v in requests:
            ru, rv = dsu.find(u), dsu.find(v)
            if ru == rv:
                ans.append(True)
                continue

            can_merge = True
            for x, y in restrictions:
                rx, ry = dsu.find(x), dsu.find(y)
                if (rx == ru and ry == rv) or (rx == rv and ry == ru):
                    can_merge = False
                    break

            if can_merge:
                dsu.union(ru, rv)
                ans.append(True)
            else:
                ans.append(False)

        return ans