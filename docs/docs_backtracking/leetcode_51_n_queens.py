"""
LeetCode 51 - N 皇后（N-Queens）

n x n 棋盘放 n 个互不攻击的皇后，返回所有摆法。
逐行回溯 + 列/对角线集合 O(1) 判重。
"""

from typing import List


# ---------------------------------------------------------------------------
# 方法一（最优）：三集合 O(1) 判重
# 时间 O(n!) 量级，空间 O(n)
# ---------------------------------------------------------------------------
def solve_n_queens(n: int) -> List[List[str]]:
    res: List[List[str]] = []
    queens: List[int] = []
    cols = set()
    diag1 = set()   # row - col
    diag2 = set()   # row + col

    def backtrack(row: int):
        if row == n:
            res.append(['.' * c + 'Q' + '.' * (n - c - 1) for c in queens])
            return
        for col in range(n):
            if col in cols or (row - col) in diag1 or (row + col) in diag2:
                continue
            queens.append(col)
            cols.add(col); diag1.add(row - col); diag2.add(row + col)
            backtrack(row + 1)
            queens.pop()
            cols.discard(col); diag1.discard(row - col); diag2.discard(row + col)

    backtrack(0)
    return res


# ---------------------------------------------------------------------------
# 方法二（暴力/次优）：每次扫描已放皇后判冲突
# 每步判重 O(n)
# ---------------------------------------------------------------------------
def solve_n_queens_naive(n: int) -> List[List[str]]:
    res: List[List[str]] = []
    queens: List[int] = []

    def is_safe(row: int, col: int) -> bool:
        for r in range(row):
            c = queens[r]
            if c == col or abs(row - r) == abs(col - c):
                return False
        return True

    def backtrack(row: int):
        if row == n:
            res.append(['.' * c + 'Q' + '.' * (n - c - 1) for c in queens])
            return
        for col in range(n):
            if is_safe(row, col):
                queens.append(col)
                backtrack(row + 1)
                queens.pop()

    backtrack(0)
    return res


if __name__ == "__main__":
    expected_counts = {1: 1, 2: 0, 3: 0, 4: 2, 5: 10, 6: 4, 7: 40, 8: 92}
    for n in range(1, 9):
        r1 = solve_n_queens(n)
        r2 = solve_n_queens_naive(n)
        ok = len(r1) == len(r2) == expected_counts[n]
        print(f"{'OK' if ok else 'FAIL'} n={n} -> {len(r1)} 个解")
