"""
LeetCode 76 - 最小覆盖子串（Minimum Window Substring）

给你一个字符串 s 和一个字符串 t，返回 s 中涵盖 t 所有字符（含重复数量）的
最小子串。如果不存在，返回空字符串 ""。

示例：s = "ADOBECODEBANC", t = "ABC" -> "BANC"
"""

from collections import Counter
from typing import Dict


# ---------------------------------------------------------------------------
# 最优解：变长滑动窗口 + 词频计数 + need 计数器
# 时间复杂度 O(|s| + |t|)，空间复杂度 O(|charset|)
# ---------------------------------------------------------------------------
def min_window(s: str, t: str) -> str:
    if not s or not t or len(s) < len(t):
        return ""

    need: Dict[str, int] = Counter(t)   # 还需要的字符及数量
    missing = len(t)                    # 还差多少个字符（含重复）才覆盖 t
    left = 0
    best_left, best_len = 0, float("inf")

    for right, ch in enumerate(s):
        # 右扩：若 ch 是 t 需要的字符，missing 减少
        if need[ch] > 0:
            missing -= 1
        need[ch] -= 1                   # 不在 t 中的字符会变成负数，不影响

        # 当 missing == 0，窗口已覆盖 t，尝试从左收缩求最小
        while missing == 0:
            if right - left + 1 < best_len:
                best_left, best_len = left, right - left + 1
            # 准备移出 s[left]
            need[s[left]] += 1
            if need[s[left]] > 0:       # 移出的是 t 需要的字符，窗口不再完整
                missing += 1
            left += 1

    return "" if best_len == float("inf") else s[best_left:best_left + best_len]


if __name__ == "__main__":
    cases = [
        ("ADOBECODEBANC", "ABC", "BANC"),
        ("a", "a", "a"),
        ("a", "aa", ""),            # t 比 s 长，无解
        ("aa", "aa", "aa"),         # 需要重复字符
        ("cabwefgewcwaefgcf", "cae", "cwae"),
        ("ab", "b", "b"),
    ]
    for s, t, expected in cases:
        got = min_window(s, t)
        status = "OK" if got == expected else "FAIL"
        print(f"{status} s={s!r} t={t!r} -> {got!r}")
