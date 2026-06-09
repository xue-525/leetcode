"""
LeetCode 438 - 找到字符串中所有字母异位词（Find All Anagrams in a String）

给定两个字符串 s 和 p，找到 s 中所有 p 的字母异位词的子串，返回这些子串的
起始索引。字母异位词指由相同字母、相同数量组成、顺序可不同的字符串。

示例：s = "cbaebabacd", p = "abc"，返回 [0, 6]
（子串 "cba"(0) 和 "bac"(6) 都是 "abc" 的异位词）
"""

from collections import Counter
from typing import List


# ---------------------------------------------------------------------------
# 最优解：定长滑动窗口 + 词频计数比较
# 时间复杂度 O(n)，空间复杂度 O(1)（字母表大小固定 26）
# ---------------------------------------------------------------------------
def find_anagrams(s: str, p: str) -> List[int]:
    n, m = len(s), len(p)
    if n < m:
        return []

    need = Counter(p)               # p 的目标词频
    window = Counter(s[:m])         # 第一个长度为 m 的窗口词频
    res = []

    if window == need:              # 先判断初始窗口
        res.append(0)

    # 窗口整体右滑：每次右进一个新字符、左出一个旧字符
    for right in range(m, n):
        window[s[right]] += 1       # 新字符进窗口
        left_char = s[right - m]    # 即将滑出窗口的字符
        window[left_char] -= 1
        if window[left_char] == 0:  # 计数归零要删除，否则 == 比较会因 0 项不等
            del window[left_char]
        if window == need:
            res.append(right - m + 1)  # 当前窗口左端下标

    return res


if __name__ == "__main__":
    cases = [
        ("cbaebabacd", "abc", [0, 6]),
        ("abab", "ab", [0, 1, 2]),
        ("aa", "bb", []),           # 无匹配
        ("a", "ab", []),            # s 比 p 短
        ("baa", "aa", [1]),
    ]
    for s, p, expected in cases:
        got = find_anagrams(s, p)
        status = "OK" if got == expected else "FAIL"
        print(f"{status} s={s!r} p={p!r} -> {got}")
