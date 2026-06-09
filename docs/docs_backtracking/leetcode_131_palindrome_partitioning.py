"""
LeetCode 131 - 分割回文串（Palindrome Partitioning）

把 s 切成若干回文子串，返回所有分割方案。回溯 + 回文判断。
示例：s="aab" -> [["a","a","b"],["aa","b"]]
"""

from typing import List


# ---------------------------------------------------------------------------
# 方法一（最优）：DP 预处理回文表 + 回溯
# 时间 O(n*2^n)，空间 O(n^2)
# ---------------------------------------------------------------------------
def partition(s: str) -> List[List[str]]:
    n = len(s)
    is_pal = [[False] * n for _ in range(n)]
    for i in range(n - 1, -1, -1):
        for j in range(i, n):
            if s[i] == s[j] and (j - i < 2 or is_pal[i + 1][j - 1]):
                is_pal[i][j] = True

    res: List[List[str]] = []
    path: List[str] = []

    def backtrack(start: int):
        if start == n:
            res.append(path[:])
            return
        for end in range(start, n):
            if is_pal[start][end]:
                path.append(s[start:end + 1])
                backtrack(end + 1)
                path.pop()

    backtrack(0)
    return res


# ---------------------------------------------------------------------------
# 方法二（次优）：回溯 + 每次现场双指针判回文
# ---------------------------------------------------------------------------
def partition_naive(s: str) -> List[List[str]]:
    res: List[List[str]] = []
    path: List[str] = []
    n = len(s)

    def is_pal(left: int, right: int) -> bool:
        while left < right:
            if s[left] != s[right]:
                return False
            left += 1
            right -= 1
        return True

    def backtrack(start: int):
        if start == n:
            res.append(path[:])
            return
        for end in range(start, n):
            if is_pal(start, end):
                path.append(s[start:end + 1])
                backtrack(end + 1)
                path.pop()

    backtrack(0)
    return res


def normalize(lst):
    return sorted(tuple(p) for p in lst)


if __name__ == "__main__":
    cases = [
        ("aab", [["a", "a", "b"], ["aa", "b"]]),
        ("a", [["a"]]),
        ("aba", [["a", "b", "a"], ["aba"]]),
    ]
    for s, expected in cases:
        r1 = normalize(partition(s))
        r2 = normalize(partition_naive(s))
        ok = r1 == r2 == normalize(expected)
        print(f"{'OK' if ok else 'FAIL'} '{s}' -> {len(r1)} 种方案")
