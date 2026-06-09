"""
LeetCode 200 - 岛屿数量（Number of Islands）

二维网格 '1'=陆地 '0'=水，求四连通的陆地连通块个数。
本质：连通分量计数（flood fill）。
"""

from collections import deque
from copy import deepcopy
from typing import List


# ---------------------------------------------------------------------------
# 方法一（最优 A）：DFS 洪水填充，原地标记
# 时间 O(mn)，空间 O(mn) 递归栈最坏
# ---------------------------------------------------------------------------
def num_islands(grid: List[List[str]]) -> int:
    if not grid or not grid[0]:
        return 0
    m, n = len(grid), len(grid[0])
    count = 0

    def dfs(r: int, c: int) -> None:
        if r < 0 or r >= m or c < 0 or c >= n or grid[r][c] != '1':
            return
        grid[r][c] = '0'
        dfs(r + 1, c)
        dfs(r - 1, c)
        dfs(r, c + 1)
        dfs(r, c - 1)

    for r in range(m):
        for c in range(n):
            if grid[r][c] == '1':
                count += 1
                dfs(r, c)
    return count


# ---------------------------------------------------------------------------
# 方法二（最优 B）：BFS 洪水填充，避免深递归
# ---------------------------------------------------------------------------
def num_islands_bfs(grid: List[List[str]]) -> int:
    if not grid or not grid[0]:
        return 0
    m, n = len(grid), len(grid[0])
    count = 0
    for r in range(m):
        for c in range(n):
            if grid[r][c] == '1':
                count += 1
                q = deque([(r, c)])
                grid[r][c] = '0'
                while q:
                    x, y = q.popleft()
                    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        nx, ny = x + dx, y + dy
                        if 0 <= nx < m and 0 <= ny < n and grid[nx][ny] == '1':
                            grid[nx][ny] = '0'
                            q.append((nx, ny))
    return count


# ---------------------------------------------------------------------------
# 方法三（次优/备选）：并查集
# ---------------------------------------------------------------------------
class UnionFind:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.count = 0

    def find(self, x: int) -> int:
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a: int, b: int) -> None:
        ra, rb = self.find(a), self.find(b)
        if ra != rb:
            self.parent[ra] = rb
            self.count -= 1


def num_islands_uf(grid: List[List[str]]) -> int:
    if not grid or not grid[0]:
        return 0
    m, n = len(grid), len(grid[0])
    uf = UnionFind(m * n)
    for r in range(m):
        for c in range(n):
            if grid[r][c] == '1':
                uf.count += 1
    for r in range(m):
        for c in range(n):
            if grid[r][c] == '1':
                for dr, dc in ((1, 0), (0, 1)):
                    nr, nc = r + dr, c + dc
                    if nr < m and nc < n and grid[nr][nc] == '1':
                        uf.union(r * n + c, nr * n + nc)
    return uf.count


if __name__ == "__main__":
    cases = [
        ([["1", "1", "0", "0", "0"],
          ["1", "1", "0", "0", "0"],
          ["0", "0", "1", "0", "0"],
          ["0", "0", "0", "1", "1"]], 3),
        ([["1", "1", "1", "1", "0"],
          ["1", "1", "0", "1", "0"],
          ["1", "1", "0", "0", "0"],
          ["0", "0", "0", "0", "0"]], 1),
        ([["0"]], 0),
    ]
    for grid, expected in cases:
        r1 = num_islands(deepcopy(grid))
        r2 = num_islands_bfs(deepcopy(grid))
        r3 = num_islands_uf(deepcopy(grid))
        status = "OK" if r1 == r2 == r3 == expected else "FAIL"
        print(f"{status} -> DFS={r1} BFS={r2} UF={r3}")
