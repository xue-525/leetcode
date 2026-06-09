"""
LeetCode 22 - 括号生成（Generate Parentheses）

生成 n 对括号的所有合法组合。带可行性剪枝的回溯。
示例：n=3 -> 5 个组合
"""

from typing import List


# ---------------------------------------------------------------------------
# 方法一（最优）：带剪枝回溯
# 时间 O(4^n/sqrt(n))，空间 O(n)
# ---------------------------------------------------------------------------
def generate_parenthesis(n: int) -> List[str]:
    res: List[str] = []
    path: List[str] = []

    def backtrack(open_cnt: int, close_cnt: int):
        if open_cnt == n and close_cnt == n:
            res.append(''.join(path))
            return
        if open_cnt < n:
            path.append('(')
            backtrack(open_cnt + 1, close_cnt)
            path.pop()
        if close_cnt < open_cnt:
            path.append(')')
            backtrack(open_cnt, close_cnt + 1)
            path.pop()

    backtrack(0, 0)
    return res


# ---------------------------------------------------------------------------
# 方法二（暴力/次优）：枚举所有 2^(2n) 串再校验
# 时间 O(n*4^n)，空间 O(n)
# ---------------------------------------------------------------------------
def generate_parenthesis_naive(n: int) -> List[str]:
    res: List[str] = []

    def is_valid(s: str) -> bool:
        bal = 0
        for ch in s:
            bal += 1 if ch == '(' else -1
            if bal < 0:
                return False
        return bal == 0

    def gen(path: List[str]):
        if len(path) == 2 * n:
            s = ''.join(path)
            if is_valid(s):
                res.append(s)
            return
        for ch in '()':
            path.append(ch)
            gen(path)
            path.pop()

    gen([])
    return res


def catalan(n):
    from math import comb
    return comb(2 * n, n) // (n + 1)


if __name__ == "__main__":
    for n in range(1, 5):
        r1 = sorted(generate_parenthesis(n))
        r2 = sorted(generate_parenthesis_naive(n))
        ok = r1 == r2 and len(r1) == catalan(n)
        print(f"{'OK' if ok else 'FAIL'} n={n} -> {len(r1)} 个 (卡特兰数={catalan(n)})")
