"""
LeetCode 994 - 腐烂的橘子（Rotting Oranges）

0=空 1=新鲜 2=腐烂；每分钟腐烂橘子感染四邻新鲜橘子。
求全部腐烂的最小分钟数，不可能则 -1。多源 BFS。
"""

from collections import deque
from copy import deepcopy
from typing import List


# ---------------------------------------------------------------------------
# 方法一（最优）：多源 BFS，层数 = 分钟数
# 时间 O(mn)，空间 O(mn)
# ---------------------------------------------------------------------------
def oranges_rotting(grid: List[List[int]]) -> int:
    m, n = len(grid), len(grid[0])
    q = deque()
    fresh = 0
    for r in range(m):
        for c in range(n):
            if grid[r][c] == 2:
                q.append((r, c))
            elif grid[r][c] == 1:
                fresh += 1

    if fresh == 0:
        return 0

    minutes = 0
    while q and fresh > 0:
        minutes += 1
        for _ in range(len(q)):
            r, c = q.popleft()
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == 1:
                    grid[nr][nc] = 2
                    fresh -= 1
                    q.append((nr, nc))

    return minutes if fresh == 0 else -1


# ---------------------------------------------------------------------------
# 方法二（暴力/次优）：逐分钟扫描模拟
# 时间 O((mn)^2)，空间 O(mn)
# ---------------------------------------------------------------------------
def oranges_rotting_sim(grid: List[List[int]]) -> int:
    m, n = len(grid), len(grid[0])
    minutes = 0
    while True:
        to_rot = []
        for r in range(m):
            for c in range(n):
                if grid[r][c] == 2:
                    for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        nr, nc = r + dr, c + dc
                        if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == 1:
                            to_rot.append((nr, nc))
        if not to_rot:
            break
        for r, c in to_rot:
            grid[r][c] = 2
        minutes += 1
    if any(grid[r][c] == 1 for r in range(m) for c in range(n)):
        return -1
    return minutes


if __name__ == "__main__":
    cases = [
        ([[2, 1, 1], [1, 1, 0], [0, 1, 1]], 4),
        ([[2, 1, 1], [0, 1, 1], [1, 0, 1]], -1),
        ([[0, 2]], 0),
    ]
    for grid, expected in cases:
        r1 = oranges_rotting(deepcopy(grid))
        r2 = oranges_rotting_sim(deepcopy(grid))
        status = "OK" if r1 == r2 == expected else "FAIL"
        print(f"{status} -> BFS={r1} 模拟={r2}")
