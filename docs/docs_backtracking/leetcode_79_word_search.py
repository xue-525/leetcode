"""
LeetCode 79 - 单词搜索（Word Search）

网格中按上下左右相邻、不复用格子拼出 word。DFS + 回溯。
"""

from copy import deepcopy
from typing import List


# ---------------------------------------------------------------------------
# 方法一（最优）：原地标记回溯
# 时间 O(mn * 3^L)，空间 O(L)
# ---------------------------------------------------------------------------
def exist(board: List[List[str]], word: str) -> bool:
    m, n = len(board), len(board[0])

    def dfs(r: int, c: int, k: int) -> bool:
        if board[r][c] != word[k]:
            return False
        if k == len(word) - 1:
            return True
        tmp = board[r][c]
        board[r][c] = '#'
        found = False
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < m and 0 <= nc < n:
                if dfs(nr, nc, k + 1):
                    found = True
                    break
        board[r][c] = tmp
        return found

    for r in range(m):
        for c in range(n):
            if dfs(r, c, 0):
                return True
    return False


# ---------------------------------------------------------------------------
# 方法二（次优）：额外 visited 集合，不剪枝
# ---------------------------------------------------------------------------
def exist_naive(board: List[List[str]], word: str) -> bool:
    m, n = len(board), len(board[0])

    def dfs(r: int, c: int, k: int, visited: set) -> bool:
        if board[r][c] != word[k]:
            return False
        if k == len(word) - 1:
            return True
        visited.add((r, c))
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < m and 0 <= nc < n and (nr, nc) not in visited:
                if dfs(nr, nc, k + 1, visited):
                    visited.discard((r, c))
                    return True
        visited.discard((r, c))
        return False

    for r in range(m):
        for c in range(n):
            if dfs(r, c, 0, set()):
                return True
    return False


if __name__ == "__main__":
    board = [["A", "B", "C", "E"],
             ["S", "F", "C", "S"],
             ["A", "D", "E", "E"]]
    cases = [("ABCCED", True), ("SEE", True), ("ABCB", False)]
    for word, expected in cases:
        r1 = exist(deepcopy(board), word)
        r2 = exist_naive(deepcopy(board), word)
        status = "OK" if r1 == r2 == expected else "FAIL"
        print(f"{status} '{word}' -> {r1}")
