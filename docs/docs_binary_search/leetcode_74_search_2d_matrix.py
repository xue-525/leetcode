"""
LeetCode 74 - 搜索二维矩阵（Search a 2D Matrix）

矩阵整体有序（每行升序 + 每行首 > 上行尾），等价于折叠的一维有序数组。
一次二分，下标用 idx//n, idx%n 还原。
"""

from typing import List


# ---------------------------------------------------------------------------
# 方法一（最优）：一维二分
# 时间 O(log(mn))，空间 O(1)
# ---------------------------------------------------------------------------
def search_matrix(matrix: List[List[int]], target: int) -> bool:
    if not matrix or not matrix[0]:
        return False
    m, n = len(matrix), len(matrix[0])
    lo, hi = 0, m * n - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        val = matrix[mid // n][mid % n]
        if val == target:
            return True
        elif val < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return False


# ---------------------------------------------------------------------------
# 方法二（暴力/次优）：遍历 + 行内剪枝
# 时间 O(mn)，空间 O(1)
# ---------------------------------------------------------------------------
def search_matrix_naive(matrix: List[List[int]], target: int) -> bool:
    for row in matrix:
        for val in row:
            if val == target:
                return True
            if val > target:
                break
    return False


if __name__ == "__main__":
    matrix = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]
    cases = [(3, True), (13, False), (1, True), (60, True), (61, False)]
    for target, expected in cases:
        r1 = search_matrix(matrix, target)
        r2 = search_matrix_naive(matrix, target)
        status = "OK" if r1 == r2 == expected else "FAIL"
        print(f"{status} target={target} -> {r1}")
