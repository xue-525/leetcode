"""
LeetCode 3 - 无重复字符的最长子串（Longest Substring Without Repeating Characters）

给定一个字符串 s，请你找出其中不含有重复字符的最长子串的长度。

示例：s = "abcabcbb"，最长无重复子串是 "abc"，长度为 3。
"""


# ---------------------------------------------------------------------------
# 最优解：变长滑动窗口 + 哈希表记录字符最近出现位置
# 时间复杂度 O(n)，空间复杂度 O(min(n, |charset|))
# ---------------------------------------------------------------------------
def length_of_longest_substring(s: str) -> int:
    last = {}                       # 字符 -> 它最近一次出现的下标
    left = 0                        # 窗口左边界
    longest = 0

    for right, ch in enumerate(s):  # right 不断右扩窗口
        # 若 ch 在窗口内出现过，把左边界跳到上次出现位置的右边
        if ch in last and last[ch] >= left:
            left = last[ch] + 1
        last[ch] = right            # 更新该字符最近出现位置
        longest = max(longest, right - left + 1)  # 当前窗口长度

    return longest


if __name__ == "__main__":
    cases = [
        ("abcabcbb", 3),    # "abc"
        ("bbbbb", 1),       # "b"
        ("pwwkew", 3),      # "wke"
        ("", 0),            # 空串
        ("au", 2),
        ("dvdf", 3),        # "vdf"，验证 left 不能回退
        (" ", 1),           # 空格也是字符
    ]
    for s, expected in cases:
        got = length_of_longest_substring(s)
        status = "OK" if got == expected else "FAIL"
        print(f"{status} {s!r} -> {got}")
